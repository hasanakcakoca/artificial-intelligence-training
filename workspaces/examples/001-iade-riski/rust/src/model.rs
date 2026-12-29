//! ONNX modelini saran katman.

use std::path::Path;

use anyhow::Result;
use ort::{environment::Environment, session::Session, value::Tensor};

/// Özellik sayısı ve sırası Python'daki FEATURES ile aynı olmalı.
pub const FEATURE_COUNT: usize = 5;

pub struct RiskModel {
    session: Session,
    _environment: Environment,
}

impl RiskModel {
    pub fn load(path: &Path) -> Result<Self> {
        let environment = ort::init().build()?;
        let session = Session::builder(&environment)?.commit_from_file(path)?;
        Ok(Self {
            session,
            _environment: environment,
        })
    }

    pub fn predict(&mut self, features: [f32; FEATURE_COUNT]) -> Result<f32> {
        let input = Tensor::from_array(([1, FEATURE_COUNT], features.to_vec()))?;
        let outputs = self.session.run(ort::inputs!["features" => input])?;
        let (_, risk) = outputs["risk"].try_extract_tensor::<f32>()?;
        Ok(risk[0])
    }
}
