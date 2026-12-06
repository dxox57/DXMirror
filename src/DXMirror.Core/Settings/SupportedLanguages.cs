using System.Globalization;

namespace DXMirror.Core.Settings;

/// <summary>Languages with complete, bundled UI resources.</summary>
public static class SupportedLanguages
{
    // English and German lead the manual picker; other names are shown in their own language.
    public static readonly IReadOnlyList<(string Code, string Name)> All = Array.AsReadOnly(new[]
    {
        ("en", "English"), ("de", "Deutsch"), ("bg", "Български"), ("cs", "Čeština"),
        ("da", "Dansk"), ("el", "Ελληνικά"), ("es", "Español"), ("et", "Eesti"),
        ("fi", "Suomi"), ("fr", "Français"), ("ga", "Gaeilge"), ("hr", "Hrvatski"),
        ("hu", "Magyar"), ("it", "Italiano"), ("lt", "Lietuvių"), ("lv", "Latviešu"),
        ("mt", "Malti"), ("nl", "Nederlands"), ("pl", "Polski"), ("pt", "Português"),
        ("ro", "Română"), ("sk", "Slovenčina"), ("sl", "Slovenščina"), ("sv", "Svenska"),
    });

    public static bool Contains(string? code) => All.Any(item => item.Code == code);

    public static string Resolve(string? setting, CultureInfo systemUiCulture)
    {
        if (Contains(setting)) return setting!;
        var systemLanguage = systemUiCulture.TwoLetterISOLanguageName;
        return Contains(systemLanguage) ? systemLanguage : "en";
    }
}
