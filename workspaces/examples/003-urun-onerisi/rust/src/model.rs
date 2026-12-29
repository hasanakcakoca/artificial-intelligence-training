//! Katalog + ONNX modeli.

use std::{fs, path::Path};

use anyhow::{Context, Result};
use ort::{environment::Environment, session::Session, value::Tensor};
use serde::Deserialize;

#[derive(Deserialize)]
pub struct Catalog {
    pub products: Vec<String>,
    pub max_basket: usize,
}

pub struct Recommender {
    session: Session,
    pub catalog: Catalog,
    _environment: Environment,
}

impl Recommender {
    pub fn load(folder: &Path) -> Result<Self> {
        let json = fs::read_to_string(folder.join("catalog.json"))
            .context("catalog.json yok; önce python/train.py çalıştır")?;
        let environment = ort::init().build()?;
        let session =
            Session::builder(&environment)?.commit_from_file(folder.join("recommender.onnx"))?;
        Ok(Self {
            session,
            catalog: serde_json::from_str(&json)?,
            _environment: environment,
        })
    }

    /// Önerilen ürün numaraları ve puanları.
    pub fn recommend(&mut self, basket: &[i64]) -> Result<(Vec<i64>, Vec<f32>)> {
        let mut ids = basket.to_vec();
        ids.resize(self.catalog.max_basket, 0); // 0 = boş yer; uzunsa kesilir
        let input = Tensor::from_array(([1, ids.len()], ids))?;
        let outputs = self.session.run(ort::inputs!["basket" => input])?;
        let (_, items) = outputs["items"].try_extract_tensor::<i64>()?;
        let (_, scores) = outputs["scores"].try_extract_tensor::<f32>()?;
        Ok((items.to_vec(), scores.to_vec()))
    }
}
