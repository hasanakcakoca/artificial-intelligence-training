//! python/tokenizer.py ile birebir aynı adımlar.

use std::collections::HashMap;

const ALLOWED: &str = "abcçdefgğhıijklmnoöpqrsştuüvwxyz0123456789";

pub fn normalize(text: &str) -> String {
    let lower = text.replace('İ', "i").replace('I', "ı").to_lowercase();
    let cleaned: String = lower
        .chars()
        .map(|c| if ALLOWED.contains(c) { c } else { ' ' })
        .collect();
    cleaned.split_whitespace().collect::<Vec<_>>().join(" ")
}

pub fn encode(text: &str, vocab: &HashMap<String, i64>, max_length: usize) -> Vec<i64> {
    // Bayt değil KARAKTER bazında kesilmeli: "ş" UTF-8'de 2 bayttır.
    let padded: Vec<char> = format!(" {} ", normalize(text)).chars().collect();
    let mut ids: Vec<i64> = padded
        .windows(3)
        .filter_map(|w| vocab.get(&w.iter().collect::<String>()).copied())
        .take(max_length)
        .collect();
    ids.resize(max_length, 0); // 0 = dolgu
    ids
}
