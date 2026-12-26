// @algo All combinations as fixed rows of 4 bytes in one block instead of many small strings; for each digit the block is copied once per letter
// @out = $.ToStrings()
/// <summary>Four characters each, the first Len count.</summary>
public record Words(uint[] Items, int Len)
{
    public string[] ToStrings() => Items.Select(w => System.Text.Encoding.ASCII.GetString(BitConverter.GetBytes(w), 0, Len)).ToArray();
}

public class Solution
{
    static readonly string[] keys = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"];

    public Words LetterCombinations(string digits)
    {
        int total = Math.Min(1, digits.Length), size = 1;
        foreach (char d in digits) total *= keys[d - '2'].Length;
        var words = new uint[total];
        for (int i = 0; i < digits.Length; i++)
        {
            string letters = keys[digits[i] - '2'];
            var first = words.AsSpan(0, size);
            for (int k = letters.Length - 1; k >= 0; k--)
            {
                uint letter = (uint)letters[k] << 8 * i;
                var to = words.AsSpan(k * size, first.Length);
                for (int j = 0; j < first.Length; j++) to[j] = first[j] | letter;
            }
            size *= letters.Length;
        }
        return new(words, digits.Length);
    }
}
