//! Ürün başlığından kategori. Kullanım: cargo run ... -- "ürün başlığı"

mod model;
mod tokenizer;

use std::{env, fs, path::Path};

use anyhow::{Result, ensure};
use model::CategoryModel;
use serde::Deserialize;

const FOLDER: &str = "workspaces/examples/002-urun-kategorisi/model";

#[derive(Deserialize)]
struct TestCase {
    title: String,
    ids: Vec<i64>,
    probabilities: Vec<f32>,
}

fn main() -> Result<()> {
    let folder = Path::new(FOLDER);
    let mut model = CategoryModel::load(folder)?;

    // Sözleşme testi: hem sayılar (ön işleme) hem olasılıklar (model) Python ile aynı mı?
    let json = fs::read_to_string(folder.join("test_cases.json"))?;
    let cases: Vec<TestCase> = serde_json::from_str(&json)?;
    for case in &cases {
        ensure!(
            model.encode(&case.title) == case.ids,
            "ön işleme farklı: '{}'",
            case.title
        );
        let scores = model.probabilities(&case.title)?;
        ensure!(
            scores
                .iter()
                .zip(&case.probabilities)
                .all(|(a, b)| (a - b).abs() <= 1e-4),
            "model sonucu farklı: '{}'",
            case.title
        );
    }
    println!("{} test örneği Python ile aynı", cases.len());

    let mut titles: Vec<String> = env::args().skip(1).collect();
    if titles.is_empty() {
        titles = [
            "Nova siyah kazak",
            "VOLT BLUETOOTH KULAKLIK",
            "Mira yüz kremi 2'li",
            "ahşap satranç takımı",
        ]
        .map(String::from)
        .to_vec();
    }
    for title in titles {
        let (label, confidence) = model.predict(&title)?;
        let action = if confidence >= 0.8 {
            "otomatik ata"
        } else {
            "insana sor"
        };
        println!(
            "{title:<28} {label:<11} %{:.0} -> {action}",
            confidence * 100.0
        );
    }
    Ok(())
}
