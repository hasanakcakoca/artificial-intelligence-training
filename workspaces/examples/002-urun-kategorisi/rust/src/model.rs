//! Sözlük + ONNX modeli.

use std::{collections::HashMap, fs, path::Path};

use anyhow::{Context, Result};
use ort::{environment::Environment, session::Session, value::Tensor};
use serde::Deserialize;

use crate::tokenizer;

#[derive(Deserialize)]
struct Vocabulary {
    labels: Vec<String>,
    max_length: usize,
    vocab: HashMap<String, i64>,
}

pub struct CategoryModel {
    session: Session,
    vocabulary: Vocabulary,
    _environment: Environment,
}

impl CategoryModel {
    pub fn load(folder: &Path) -> Result<Self> {
        let json = fs::read_to_string(folder.join("vocab.json"))
            .context("vocab.json yok; önce python/train.py çalıştır")?;
        let environment = ort::init().build()?;
        let session =
            Session::builder(&environment)?.commit_from_file(folder.join("category.onnx"))?;
        Ok(Self {
            session,
            vocabulary: serde_json::from_str(&json)?,
            _environment: environment,
        })
    }

    pub fn encode(&self, title: &str) -> Vec<i64> {
        tokenizer::encode(title, &self.vocabulary.vocab, self.vocabulary.max_length)
    }

    pub fn probabilities(&mut self, title: &str) -> Result<Vec<f32>> {
        let ids = self.encode(title);
        let input = Tensor::from_array(([1, self.vocabulary.max_length], ids))?;
        let outputs = self.session.run(ort::inputs!["ids" => input])?;
        let (_, scores) = outputs["probabilities"].try_extract_tensor::<f32>()?;
        Ok(scores.to_vec())
    }

    pub fn predict(&mut self, title: &str) -> Result<(String, f32)> {
        let scores = self.probabilities(title)?;
        let (best, score) = scores
            .iter()
            .enumerate()
            .max_by(|a, b| a.1.total_cmp(b.1))
            .context("model boş çıktı verdi")?;
        Ok((self.vocabulary.labels[best].clone(), *score))
    }
}
