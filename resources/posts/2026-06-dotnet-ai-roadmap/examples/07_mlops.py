"""MLOps: veri kayması (PSI), model kayıt defteri ve yayına alma kapısı. Ek paket gerekmez."""

import math
import random


def psi(reference, current, bins=10):
    """Population Stability Index: iki dağılımın ne kadar ayrıştığını ölçer."""
    edges = sorted(reference)
    cuts = [edges[len(edges) * i // bins] for i in range(1, bins)]

    def share(data):
        counts = [0] * bins
        for x in data:
            counts[sum(x > c for c in cuts)] += 1
        return [max(n / len(data), 1e-4) for n in counts]

    return sum((c - r) * math.log(c / r) for r, c in zip(share(reference), share(current)))


def promote(registry, candidate, min_gain=0.01):
    """Aday yalnız üretimdekinden belirgin iyiyse ve eşiği geçiyorsa yayına alınır."""
    current = registry["production"]
    ok = candidate["f1"] >= 0.80 and candidate["f1"] - current["f1"] >= min_gain
    if ok:
        registry["previous"], registry["production"] = current, candidate
    return "yayında" if ok else "reddedildi"


random.seed(7)
training = [random.gauss(500, 100) for _ in range(2000)]  # eğitimdeki sipariş tutarları
for label, mean in [("benzer hafta", 500), ("kampanya haftası", 650)]:
    value = psi(training, [random.gauss(mean, 100) for _ in range(500)])
    status = "UYARI: incele" if value > 0.2 else "normal"
    print(f"{label:18} PSI={value:.3f}  {status}")

registry = {"production": {"version": "1.0", "f1": 0.84}}
for candidate in [{"version": "1.1", "f1": 0.842}, {"version": "1.2", "f1": 0.87}]:
    print(f"model {candidate['version']} (f1={candidate['f1']}): {promote(registry, candidate)}")
print("üretimde:", registry["production"]["version"], "| geri dönüş için:", registry["previous"]["version"])
