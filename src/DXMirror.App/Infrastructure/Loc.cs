using System.Globalization;
using System.Windows;

namespace DXMirror.App.Infrastructure;

/// <summary>
/// Runtime-switchable localisation. Strings live in Localization/Strings.*.xaml
/// (keys "S.*"); XAML uses {DynamicResource S.Key}, code uses <see cref="Get"/>.
/// </summary>
public static class Loc
{
    private static ResourceDictionary? _current;
    public static string Language { get; private set; } = "en";

    public static event Action? LanguageChanged;

    // Capture the Windows UI culture before Apply changes the default UI culture.
    private static readonly CultureInfo SystemUiCulture = CultureInfo.CurrentUICulture;

    public static string Resolve(string setting) =>
        setting is "de" or "en" or "fr"
            ? setting
            : SystemUiCulture.TwoLetterISOLanguageName is "de" or "fr" ? SystemUiCulture.TwoLetterISOLanguageName : "en";

    public static void Apply(string setting)
    {
        var lang = Resolve(setting);
        var dict = new ResourceDictionary
        {
            Source = new Uri($"pack://application:,,,/DXMirror;component/Localization/Strings.{lang}.xaml", UriKind.Absolute),
        };
        var merged = Application.Current.Resources.MergedDictionaries;
        if (_current is not null) merged.Remove(_current);
        merged.Add(dict);
        _current = dict;
        Language = lang;
        var culture = new CultureInfo(lang);
        CultureInfo.DefaultThreadCurrentUICulture = culture;
        LanguageChanged?.Invoke();
    }

    public static string Get(string key) =>
        Application.Current?.TryFindResource("S." + key) as string ?? key;

    public static string Format(string key, params object?[] args) =>
        string.Format(CultureInfo.CurrentCulture, Get(key), args);
}
