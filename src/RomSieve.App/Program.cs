using System;
using System.Linq;
using Avalonia;
using Avalonia.Media;
using RomSieve.App.Services;
using RomSieve.Core.Services;

namespace RomSieve.App;

internal sealed class Program
{
    [STAThread]
    public static void Main(string[] args)
    {
        // Installed first, so that an exception while the application starts leaves its report as well
        var configPath = new ConfigurationService().GetDefaultConfigPath();
        CrashHandler.Current = new CrashHandler(new CrashReportService(CrashReportService.GetCrashDirectory(configPath)), Console.Error);
        CrashHandler.Current.InstallProcessHandlers();

        BuildAvaloniaApp().StartWithClassicDesktopLifetime(args);
    }

    public static AppBuilder BuildAvaloniaApp()
        => AppBuilder.Configure<App>()
            .UsePlatformDetect()
            .WithInterFont()
            .With(new FontManagerOptions { FontFallbacks = JapaneseFontFallbacks })
            .LogToTrace();

    /// <summary>
    /// Fonts tried first for the characters Inter has not (kana, kanji), so that Japanese text is drawn with a
    /// Japanese font rather than with the first CJK font of the system, often a Chinese one: Windows, then Linux.
    /// </summary>
    private static readonly FontFallback[] JapaneseFontFallbacks =
    [
        .. new[]
        {
            "Yu Gothic UI", "Meiryo UI", "Meiryo", "MS UI Gothic",
            "Noto Sans CJK JP", "Noto Sans JP", "IPAexGothic", "IPAGothic", "TakaoGothic"
        }.Select(name => new FontFallback { FontFamily = new FontFamily(name) })
    ];
}
