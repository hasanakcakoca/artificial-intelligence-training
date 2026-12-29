using System.Text;

/// <summary>python/tokenizer.py ile birebir aynı adımlar.</summary>
public static class Tokenizer
{
    private const string Allowed = "abcçdefgğhıijklmnoöpqrsştuüvwxyz0123456789";

    public static string Normalize(string text)
    {
        var lower = text.Replace("İ", "i").Replace("I", "ı").ToLowerInvariant();
        var cleaned = new StringBuilder(lower.Length);
        foreach (var c in lower) cleaned.Append(Allowed.Contains(c) ? c : ' ');
        return string.Join(' ', cleaned.ToString().Split(' ', StringSplitOptions.RemoveEmptyEntries));
    }

    public static long[] Encode(string text, IReadOnlyDictionary<string, long> vocab, int maxLength)
    {
        var padded = $" {Normalize(text)} ";
        var ids = new long[maxLength]; // başlangıçta hepsi 0 = dolgu
        var count = 0;
        for (var i = 0; i + 3 <= padded.Length && count < maxLength; i++)
        {
            if (vocab.TryGetValue(padded.Substring(i, 3), out var id)) ids[count++] = id;
        }
        return ids;
    }
}
