//! 3. adım (Rust): aynı modeli küçük ve hızlı bir programda kullan.

mod model;

use std::{env, fs, path::PathBuf};

use anyhow::{Context, Result, ensure};
use model::{FEATURE_COUNT, RiskModel};
use serde::Deserialize;

#[derive(Deserialize)]
struct TestCase {
    features: [f32; FEATURE_COUNT],
    risk: f32,
}

fn main() -> Result<()> {
    let folder = PathBuf::from(
        env::args()
            .nth(1)
            .unwrap_or_else(|| "workspaces/examples/001-iade-riski/model".into()),
    );
    let mut model = RiskModel::load(&folder.join("return_risk.onnx"))?;

    // Önce sözleşme testi: Python ile aynı sonucu veriyor muyuz?
    let json = fs::read_to_string(folder.join("test_cases.json"))
        .context("test_cases.json yok; önce python/train.py çalıştır")?;
    let cases: Vec<TestCase> = serde_json::from_str(&json)?;
    let mut difference = 0.0_f32;
    for case in &cases {
        difference = difference.max((model.predict(case.features)? - case.risk).abs());
    }
    println!(
        "{} test örneği, Python ile en büyük fark: {difference:.6}",
        cases.len()
    );
    ensure!(difference <= 1e-4, "model sonuçları Python ile uyuşmuyor");

    // [fiyat, indirim, teslimat günü, geçmiş iade oranı, bedenli mi]
    let orders = [
        ("Kulaklık, hızlı teslimat", [900.0, 0.05, 2.0, 0.05, 0.0]),
        ("Ayakkabı, sık iade eden", [1800.0, 0.50, 9.0, 0.60, 1.0]),
    ];
    for (name, features) in orders {
        let risk = model.predict(features)?;
        let action = if risk >= 0.5 {
            "beden rehberini göster"
        } else {
            "normal akış"
        };
        println!("{name:<28} iade riski %{:.0} -> {action}", risk * 100.0);
    }
    Ok(())
}
