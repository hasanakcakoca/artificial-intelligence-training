from metin_siniflandirma.data import generate
from metin_siniflandirma.train import train_tfidf


def test_generation_is_reproducible():
    assert generate(per_template=2)[0].equals(generate(per_template=2)[0])


def test_tfidf_beats_random_guess_on_unseen_templates():
    train, test = generate()
    model = train_tfidf(train.text, train.label)
    assert (model.predict(test.text) == test.label).mean() > 0.3  # 5 sınıf: rastgele %20
