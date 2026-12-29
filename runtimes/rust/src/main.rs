//! Python'da eğitilen modeli Rust ile çalıştırır, sonra yerel dil modeline soru sorar.

use std::{env, fs, path::PathBuf};

use anyhow::{Context, Result};
use ort::{session::Session, value::Tensor};
use serde_json::{Value, json};

const CLASSES: [&str; 10] = [
    "tişört",
    "pantolon",
    "kazak",
    "elbise",
    "mont",
    "sandalet",
    "gömlek",
    "spor ayakkabı",
    "çanta",
    "bot",
];

fn main() -> Result<()> {
    let artifacts = PathBuf::from(
        env::args()
            .nth(1)
            .unwrap_or_else(|| "projects/goruntu-tanima/artifacts".into()),
    );

    // 1) ONNX ile çıkarım. Oturum (session) pahalıdır: bir kez oluştur, tekrar kullan.
    let environment = ort::init().build()?; // süreç başına tek ortam
    let mut session =
        Session::builder(&environment)?.commit_from_file(artifacts.join("cnn.onnx"))?;

    let pixels: Vec<f32> = fs::read(artifacts.join("sample.bin"))
        .context("sample.bin yok; önce export_onnx çalıştır")?
        .chunks_exact(4)
        .map(|b| f32::from_le_bytes([b[0], b[1], b[2], b[3]]))
        .collect();
    let image = Tensor::from_array(([1usize, 1, 28, 28], pixels))?; // adet, kanal, yükseklik, genişlik

    let outputs = session.run(ort::inputs!["image" => image])?;
    let (_, logits) = outputs["logits"].try_extract_tensor::<f32>()?;
    let best = (0..logits.len())
        .max_by(|&a, &b| logits[a].total_cmp(&logits[b]))
        .context("model boş çıktı verdi")?;

    let expected = fs::read_to_string(artifacts.join("expected.txt"))?;
    let mut difference = 0.0_f32;
    for (value, text) in logits.iter().zip(expected.split_whitespace()) {
        difference = difference.max((value - text.parse::<f32>()?).abs());
    }
    println!(
        "Rust tahmini: {}  (Python ile en büyük fark: {difference:.4})",
        CLASSES[best]
    );

    // 2) Yerel dil modeli: Ollama'nın HTTP API'si.
    let model = env::var("CHAT_MODEL").unwrap_or_else(|_| "qwen3:8b".into());
    let answer: Value = ureq::post("http://127.0.0.1:11434/api/chat")
        .send_json(json!({
            "model": model,
            "stream": false,
            "think": false,
            "messages": [{ "role": "user", "content": "ONNX nedir? Tek cümleyle Türkçe anlat." }],
        }))?
        .body_mut()
        .read_json()?;
    println!(
        "{}",
        answer["message"]["content"].as_str().unwrap_or_default()
    );
    Ok(())
}
