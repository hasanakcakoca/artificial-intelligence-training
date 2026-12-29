# Token: model metni nasıl görür?

Model harf veya kelime değil **token** görür: sık geçen metin parçaları. Her token bir sayıdır.

```mermaid
flowchart LR
  A["'kargom gelmedi'"] --> B["parçalar (temsili): kar · gom · gel · medi"] --> C["sayılar: 812 · 4051 · 97 · 2210"]
```

(Yukarıdaki parçalar ve sayılar temsilidir; her modelin kendi sözlüğü vardır.)

## Neden önemli?

- **Bağlam penceresi (context window):** modelin bir seferde görebildiği token sayısı sınırlıdır.
- **Maliyet ve hız:** token sayısıyla artar.
- **Türkçe:** eklemeli bir dil olduğu için aynı anlam çoğu zaman İngilizceden daha fazla token tutar.
- Harf sayma gibi işlerde modellerin zorlanmasının bir nedeni harfleri tek tek görmemeleridir.

## En basit tokenizer: karakter

[Lab 04](../../labs/04-mini-gpt/README.md) her karakteri bir token sayar:

```python
text = "merhaba"
chars = sorted(set(text))  # sözlük
to_id = {c: i for i, c in enumerate(chars)}
print([to_id[c] for c in text])  # [4, 2, 5, 3, 0, 1, 0]
```

Gerçek modeller, sık geçen karakter çiftlerini birleştirerek sözlük kuran **BPE** benzeri yöntemler kullanır.

## Alıştırma

Yukarıdaki kodu kendi adınla çalıştır. Sözlükte olmayan bir harf içeren metni kodlamaya çalışırsan ne olur?
