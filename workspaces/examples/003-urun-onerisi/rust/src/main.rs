//! Sepete göre öneri. Kullanım: cargo run ... -- "çadır" "termos"

mod model;

use std::{env, fs, path::Path};

use anyhow::{Context, Result, ensure};
use model::Recommender;
use serde::Deserialize;

const FOLDER: &str = "workspaces/examples/003-urun-onerisi/model";

#[derive(Deserialize)]
struct TestCase {
    basket: Vec<i64>,
    items: Vec<i64>,
    scores: Vec<f32>,
}

fn main() -> Result<()> {
    let folder = Path::new(FOLDER);
    let mut model = Recommender::load(folder)?;

    // Sözleşme testi: Python ile aynı ürünler, aynı puanlar mı?
    let json = fs::read_to_string(folder.join("test_cases.json"))?;
    let cases: Vec<TestCase> = serde_json::from_str(&json)?;
    for case in &cases {
        let (items, scores) = model.recommend(&case.basket)?;
        let close = scores
            .iter()
            .zip(&case.scores)
            .all(|(a, b)| (a - b).abs() <= 1e-4);
        ensure!(
            items == case.items && close,
            "uyuşmazlık: sepet {:?}",
            case.basket
        );
    }
    println!("{} test sepeti Python ile aynı", cases.len());

    let mut names: Vec<String> = env::args().skip(1).collect();
    if names.is_empty() {
        names = ["çadır", "termos"].map(String::from).to_vec();
    }
    let mut basket = Vec::new();
    for name in &names {
        let id = model
            .catalog
            .products
            .iter()
            .position(|p| p == name)
            .filter(|&i| i > 0)
            .with_context(|| format!("katalogda yok: {name}"))?;
        basket.push(id as i64);
    }

    let (items, scores) = model.recommend(&basket)?;
    println!("Sepet: {}", names.join(", "));
    for (item, score) in items.iter().zip(scores) {
        let name = &model.catalog.products[*item as usize];
        println!("  öneri: {name:<18} %{:.0}", score * 100.0);
    }
    Ok(())
}
