// Topal Mod kurulum programi - evgalli.   csc /define:KALDIR ile ayni dosyadan kucuk kaldirma programi derlenir.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.IO.Compression;
using System.Reflection;
using System.Text.RegularExpressions;
using System.Threading;
using System.Windows.Forms;
using Microsoft.Win32;
#if KALDIR
[assembly: AssemblyTitle("Topal Mod Kaldırma")]
#else
[assembly: AssemblyTitle("Topal Mod Kurulumu")]
#endif
[assembly: AssemblyProduct("Topal Mod - GTA San Andreas")]
[assembly: AssemblyCompany("evgalli")]
[assembly: AssemblyCopyright("Yapımcı: evgalli")]
[assembly: AssemblyVersion("2.2.1.0")]
[assembly: AssemblyFileVersion("2.2.1.0")]

class Dur : Exception { public int Kod; public Dur(int k, string m) : base(m) { Kod = k; } }

static class Is
{
    public const string Ad = "Topal Mod - GTA San Andreas", Anahtar = @"Software\Microsoft\Windows\CurrentVersion\Uninstall\TopalModGTASA", Kaldirici = "TopalMod_Kaldir.exe";
    public static readonly string[] Klasorler = { "Topal Arabalar", "Topal CJ Evi", "Topal Dostlar", "Topal Dusmanlar", "Topal Ev", "Topal Gorevler", "Topal HUD", "Topal Isaretler", "Topal Menu", "Topal Sehir", "Topal Silahlar", "Topal Skin" };
    public static Action<int, string> Durum = delegate { };
    public static bool Kayitsiz;

    public static string Exe(string k) { foreach (string n in new[] { "gta_sa.exe", "gta-sa.exe" }) if (File.Exists(Path.Combine(k, n))) return Path.Combine(k, n); return null; }

    /* 1.0 US: oyunun bilinen iki yerindeki baytlara bakilir */
    public static bool Surum10(string exe)
    {
        try
        {
            using (BinaryReader r = new BinaryReader(File.OpenRead(exe)))
            {
                r.BaseStream.Position = 0x3C; int pe = r.ReadInt32(); r.BaseStream.Position = pe + 6; int n = r.ReadUInt16(); r.BaseStream.Position = pe + 20; int oh = r.ReadUInt16();
                return Oku(r, pe + 24 + oh, n, 0x69EB0, new byte[] { 0x66, 0xFF, 0x05, 0xF4, 0x47, 0xA4, 0x00 }) && Oku(r, pe + 24 + oh, n, 0x183820, new byte[] { 0xA0, 0x15, 0x87, 0xBA, 0x00 });
            }
        }
        catch (IOException) { return false; }
    }
    static bool Oku(BinaryReader r, int tablo, int n, uint rva, byte[] beklenen)
    {
        for (int i = 0; i < n; i++)
        {
            r.BaseStream.Position = tablo + 40 * i + 12; uint va = r.ReadUInt32(), boy = r.ReadUInt32(), yer = r.ReadUInt32(); if (rva < va || rva >= va + boy) continue;
            r.BaseStream.Position = yer + rva - va; byte[] b = r.ReadBytes(beklenen.Length); for (int j = 0; j < beklenen.Length; j++) if (j >= b.Length || b[j] != beklenen[j]) return false; return true;
        }
        return false;
    }
#if DENEME
    public static bool OyunAcik() { return false; }          /* yalniz deneme derlemesi */
#else
    public static bool OyunAcik() { return Process.GetProcessesByName("gta_sa").Length + Process.GetProcessesByName("gta-sa").Length > 0; }
#endif
    public static bool Yazilir(string k) { string p = Path.Combine(k, "topal_deneme.tmp"); try { File.WriteAllText(p, "x"); File.Delete(p); return true; } catch (UnauthorizedAccessException) { return false; } catch (IOException) { return false; } }

    public static void Denetle(string k)
    {
        if (string.IsNullOrEmpty(k) || !Directory.Exists(k) || Exe(k) == null) throw new Dur(2, "Bu klasörde gta_sa.exe yok. GTA San Andreas'ın kurulu olduğu klasörü seç.");
        if (OyunAcik()) throw new Dur(4, "Oyun şu an açık. Kapatıp yeniden dene.");
    }
    static void Cikar(ZipArchive z, string kok, Func<string, bool> istenen, int bas, int son, string ne)
    {
        string tam = Path.GetFullPath(kok).TrimEnd('\\') + "\\"; int i = 0, n = z.Entries.Count;
        foreach (ZipArchiveEntry e in z.Entries)
        {
            i++; if (!istenen(e.FullName)) continue;
            string h = Path.GetFullPath(Path.Combine(tam, e.FullName)); if (!h.StartsWith(tam, StringComparison.OrdinalIgnoreCase)) throw new Dur(5, "Pakette geçersiz bir dosya yolu var."); if (e.FullName.EndsWith("/")) { Directory.CreateDirectory(h); continue; }
            Directory.CreateDirectory(Path.GetDirectoryName(h)); e.ExtractToFile(h, true); if (i % 8 == 0 || i == n) Durum(bas + (son - bas) * i / n, ne);
        }
    }
    static void Sil(string k) { if (!Directory.Exists(k)) return; foreach (string f in Directory.GetFiles(k, "*", SearchOption.AllDirectories)) File.SetAttributes(f, FileAttributes.Normal); Directory.Delete(k, true); }
#if !KALDIR
    /* hepsi setup'in icindeki paketten kurulur, internet gerekmez; oyunda zaten varsa dokunulmaz */
    class Arac { public string Dosya, Ad; public string[] Parca; }
    static readonly Arac[] Araclar = {
        new Arac { Dosya = "CLEO.asi", Ad = "CLEO", Parca = new[] { "CLEO.asi", "bass.dll", "vorbisFile.dll", "vorbisHooked.dll", "cleo/" } },
        new Arac { Dosya = "modloader.asi", Ad = "Mod Loader", Parca = new[] { "modloader.asi", "modloader/.data/" } },
        new Arac { Dosya = "SilentPatchSA.asi", Ad = "SilentPatch", Parca = new[] { "SilentPatchSA." } },
        new Arac { Dosya = "scripts\\GTASA.WidescreenFix.asi", Ad = "Widescreen Fix", Parca = new[] { "scripts/" } } };
    static bool Var(string k, Arac a) { return File.Exists(Path.Combine(k, a.Dosya)) || File.Exists(Path.Combine(k, "scripts", a.Dosya)) || File.Exists(Path.Combine(k, Path.GetFileName(a.Dosya))); }
    public static string Eksikler(string k) { List<string> l = new List<string>(); foreach (Arac a in Araclar) if (!Var(k, a)) l.Add(a.Ad); return string.Join(", ", l.ToArray()); }
    static void AracKur(ZipArchive z, string k)
    {
        int s = 0; foreach (Arac a in Araclar)
        {
            s++; if (Var(k, a)) continue; string[] parca = a.Parca; Func<string, bool> bu = delegate (string n) { foreach (string q in parca) if (n.StartsWith(q, StringComparison.OrdinalIgnoreCase)) return true; return false; };
            foreach (ZipArchiveEntry e in z.Entries) if (bu(e.FullName) && !e.FullName.EndsWith("/") && File.Exists(Path.Combine(k, e.FullName))) { string y = Path.Combine(k, "Topal_yedek", e.FullName); Directory.CreateDirectory(Path.GetDirectoryName(y)); if (!File.Exists(y)) File.Copy(Path.Combine(k, e.FullName), y); }
            Cikar(z, k, bu, s * 4 - 4, s * 4, a.Ad + " kuruluyor...");
        }
    }
    public static void Kur(string k, bool araclar)
    {
        Denetle(k); if (!Yazilir(k)) throw new Dur(7, "Bu klasöre yazma izni yok."); DriveInfo d = new DriveInfo(Path.GetPathRoot(Path.GetFullPath(k))); if (d.AvailableFreeSpace < 1000L << 20) throw new Dur(8, "Diskte en az 1 GB boş yer olmalı.");
        string ml = Path.Combine(k, "modloader"); Durum(16, "Eski Topal dosyaları temizleniyor..."); foreach (string f in Klasorler) Sil(Path.Combine(ml, f));
        Assembly as_ = Assembly.GetExecutingAssembly(); using (ZipArchive z = new ZipArchive(as_.GetManifestResourceStream("paket.zip"), ZipArchiveMode.Read)) { if (araclar) AracKur(z, k); Cikar(z, k, delegate (string n) { return n.StartsWith("modloader/Topal "); }, 17, 97, "Topal Mod kuruluyor..."); }
        string kal = Path.Combine(k, Kaldirici); using (Stream s = as_.GetManifestResourceStream("kaldir.exe")) using (FileStream o = File.Create(kal)) s.CopyTo(o);
        if (!Kayitsiz) using (RegistryKey r = Registry.CurrentUser.CreateSubKey(Anahtar)) { r.SetValue("DisplayName", Ad); r.SetValue("Publisher", "evgalli"); r.SetValue("DisplayVersion", "2.2.1"); r.SetValue("DisplayIcon", kal); r.SetValue("InstallLocation", k); r.SetValue("UninstallString", "\"" + kal + "\""); r.SetValue("NoModify", 1); r.SetValue("NoRepair", 1); r.SetValue("EstimatedSize", 640000); }
        Durum(100, "Kurulum tamam. İyi eğlenceler!");
    }
#endif
    public static void Kaldir(string k)
    {
        Denetle(k); int i = 0; foreach (string f in Klasorler) { Durum(5 + 90 * i++ / Klasorler.Length, f + " siliniyor..."); Sil(Path.Combine(k, "modloader", f)); }
        string kal = Path.Combine(k, Kaldirici); for (int t = 0; t < 10 && File.Exists(kal); t++) try { File.Delete(kal); } catch (UnauthorizedAccessException) { Thread.Sleep(300); } catch (IOException) { Thread.Sleep(300); }
        if (!Kayitsiz) Registry.CurrentUser.DeleteSubKeyTree(Anahtar, false); Durum(100, "Topal Mod kaldırıldı. CLEO, Mod Loader, SilentPatch ve Widescreen Fix yerinde duruyor.");
    }
    public static string Bul()
    {
        List<string> l = new List<string>(); string yan = Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location); l.Add(yan);
        foreach (string a in new[] { @"HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Valve\Steam|InstallPath", @"HKEY_CURRENT_USER\Software\Valve\Steam|SteamPath" })
        {
            string[] p = a.Split('|'); string s = Registry.GetValue(p[0], p[1], null) as string; if (s == null) continue; List<string> kut = new List<string>(); kut.Add(s); string v = Path.Combine(s, @"steamapps\libraryfolders.vdf");
            try { if (File.Exists(v)) foreach (Match m in Regex.Matches(File.ReadAllText(v), "\"path\"\\s+\"([^\"]+)\"")) kut.Add(m.Groups[1].Value.Replace(@"\\", @"\")); } catch (IOException) { }
            foreach (string q in kut) l.Add(Path.Combine(q, @"steamapps\common\Grand Theft Auto San Andreas"));
        }
        string rs = Registry.GetValue(@"HKEY_LOCAL_MACHINE\SOFTWARE\WOW6432Node\Rockstar Games\GTA San Andreas\Installation", "ExePath", null) as string; if (rs != null) try { l.Add(Path.GetDirectoryName(rs.Trim('"'))); } catch (ArgumentException) { }
        l.Add(@"C:\Program Files (x86)\Rockstar Games\GTA San Andreas"); foreach (string q in l) try { if (Exe(q) != null) return Path.GetFullPath(q); } catch (ArgumentException) { } return "";
    }
}

class Pencere : Form
{
    TextBox yol; Button kur, kaldir, sec; CheckBox arac; ProgressBar cubuk; Label yazi, uyari;
    static readonly Color Koyu = Color.FromArgb(20, 12, 34), Panel_ = Color.FromArgb(38, 24, 62), Mor = Color.FromArgb(150, 70, 220), Camgobegi = Color.FromArgb(72, 214, 240);
    Button Dugme(string t, int x, int y, int w, Color c) { Button b = new Button { Text = t, Left = x, Top = y, Width = w, Height = 36, FlatStyle = FlatStyle.Flat, BackColor = c, ForeColor = Color.White }; b.FlatAppearance.BorderSize = 0; Controls.Add(b); return b; }
    Label Yazi(string t, int x, int y, int w, int h, Color c) { Label l = new Label { Text = t, Left = x, Top = y, Width = w, Height = h, ForeColor = c }; Controls.Add(l); return l; }
    public Pencere(string k)
    {
        AutoScaleMode = AutoScaleMode.None; Font = new Font("Segoe UI", 13F, FontStyle.Regular, GraphicsUnit.Pixel); Text = "Topal Mod"; BackColor = Koyu; ForeColor = Color.White; FormBorderStyle = FormBorderStyle.FixedSingle; MaximizeBox = false; StartPosition = FormStartPosition.CenterScreen; Icon = Icon.ExtractAssociatedIcon(Assembly.GetExecutingAssembly().Location); int y = 20;
#if !KALDIR
        Image im = Image.FromStream(Assembly.GetExecutingAssembly().GetManifestResourceStream("afis.png")); Controls.Add(new PictureBox { Image = im, Left = 0, Top = 0, Width = 640, Height = im.Height, SizeMode = PictureBoxSizeMode.StretchImage }); y = im.Height + 14;
#endif
        Yazi("GTA San Andreas klasörü", 24, y, 400, 20, Camgobegi); y += 24; yol = new TextBox { Left = 24, Top = y + 4, Width = 480, Text = k, BackColor = Panel_, ForeColor = Color.White, BorderStyle = BorderStyle.FixedSingle }; Controls.Add(yol); sec = Dugme("Seç", 516, y - 2, 100, Panel_); y += 44;
#if !KALDIR
        arac = new CheckBox { Left = 24, Top = y, Width = 592, Height = 24, Checked = true }; Controls.Add(arac); y += 28;
#endif
        uyari = Yazi("", 24, y, 592, 40, Color.FromArgb(255, 194, 75)); y += 44; cubuk = new ProgressBar { Left = 24, Top = y, Width = 592, Height = 14 }; Controls.Add(cubuk); y += 22; yazi = Yazi("", 24, y, 592, 44, Color.White); y += 48;
#if !KALDIR
        kur = Dugme("Kur", 24, y, 200, Mor); kur.Font = new Font("Segoe UI", 15F, FontStyle.Bold, GraphicsUnit.Pixel); kur.Click += delegate { Baslat(true); };
        kaldir = Dugme("Kaldır", 236, y, 120, Panel_);
#else
        kaldir = Dugme("Kaldır", 24, y, 200, Mor);
#endif
        kaldir.Click += delegate { if (MessageBox.Show(this, "Topal Mod kaldırılsın mı? Oyunun kendi dosyaları ve kayıtların olduğu gibi kalır.", Text, MessageBoxButtons.YesNo, MessageBoxIcon.Question) == DialogResult.Yes) Baslat(false); };
        Label im2 = Yazi("Yapımcı: evgalli", 376, y + 4, 240, 20, Color.FromArgb(185, 174, 203)); im2.TextAlign = ContentAlignment.MiddleRight; Label im3 = Yazi("Hayran yapımı, resmî değildir", 376, y + 22, 240, 20, Color.FromArgb(130, 118, 150)); im3.TextAlign = ContentAlignment.MiddleRight; ClientSize = new Size(640, y + 56);
        sec.Click += delegate { using (FolderBrowserDialog d = new FolderBrowserDialog { Description = "GTA San Andreas klasörünü seç", SelectedPath = yol.Text }) if (d.ShowDialog(this) == DialogResult.OK) yol.Text = d.SelectedPath; }; yol.TextChanged += delegate { Bak(); }; Bak();
    }
    void Bak()
    {
        string k = yol.Text.Trim(), e = null; try { e = Is.Exe(k); } catch (ArgumentException) { } uyari.Text = e == null ? "Bu klasörde gta_sa.exe bulunamadı." : Is.Surum10(e) ? "" : "Oyun 1.0 US sürümü değil. Mod bu sürüm için yapıldı, önce oyunu 1.0 US'ye düşürmen gerekir."; kaldir.Enabled = e != null;
#if !KALDIR
        kur.Enabled = e != null; string q = e == null ? "" : Is.Eksikler(k); arac.Enabled = q != ""; arac.Text = q == "" ? "Gerekli araçlar hazır (CLEO, Mod Loader, SilentPatch, Widescreen Fix)" : "Gerekli araçları da kur: " + q;
#endif
    }
    void Baslat(bool kurulum)
    {
        string k = yol.Text.Trim(); bool a = arac != null && arac.Checked, hata = false; if (!Is.Yazilir(k)) { Program.Yonetici(k); Close(); return; }
        if (kurulum && !Is.Surum10(Is.Exe(k)) && MessageBox.Show(this, "Oyun 1.0 US sürümü değil. Mod büyük olasılıkla çalışmaz. Yine de kurulsun mu?", Text, MessageBoxButtons.YesNo, MessageBoxIcon.Warning, MessageBoxDefaultButton.Button2) != DialogResult.Yes) return;
        foreach (Control c in Controls) if (c is Button || c is TextBox || c is CheckBox) c.Enabled = false; Is.Durum = delegate (int y, string t) { BeginInvoke((Action)delegate { cubuk.Value = y; if (!hata) yazi.Text = t; }); };
        Thread th = new Thread(delegate () {
            string m = null; try {
#if !KALDIR
                if (kurulum) Is.Kur(k, a); else
#endif
                Is.Kaldir(k); } catch (Dur x) { m = x.Message; } catch (IOException x) { m = "Dosya hatası: " + x.Message; } catch (UnauthorizedAccessException x) { m = "İzin hatası: " + x.Message; } catch (InvalidDataException x) { m = "Paket bozuk: " + x.Message; }
            BeginInvoke((Action)delegate { foreach (Control c in Controls) c.Enabled = true; Bak(); if (m != null) { hata = true; cubuk.Value = 0; yazi.Text = "Tamamlanamadı."; MessageBox.Show(this, m, Text, MessageBoxButtons.OK, MessageBoxIcon.Warning); } });
        }); th.IsBackground = false; th.Start();
    }
}

static class Program
{
    public static void Yonetici(string k) { try { Process.Start(new ProcessStartInfo(Assembly.GetExecutingAssembly().Location, "/klasor \"" + k.TrimEnd('\\') + "\"") { Verb = "runas", UseShellExecute = true }); } catch (System.ComponentModel.Win32Exception) { } }
    [STAThread]
    static int Main(string[] a)
    {
        string k = null; bool sessiz = false, kaldir = false, arac = true, yanlis = false; for (int i = 0; i < a.Length; i++) switch (a[i].ToLowerInvariant()) { case "/klasor": if (i + 1 < a.Length) k = a[++i]; break; case "/sessiz": sessiz = true; break; case "/kaldir": kaldir = true; break; case "/kayitsiz": Is.Kayitsiz = true; break; case "/yukleyicisiz": arac = false; break; default: if (a[i].StartsWith("/klasor=", StringComparison.OrdinalIgnoreCase)) k = a[i].Substring(8).Trim('"'); else if (a[i].StartsWith("/")) yanlis = true; break; }
#if KALDIR
        kaldir = true; string ben = Assembly.GetExecutingAssembly().Location, yer = Path.Combine(Path.GetTempPath(), "TopalModKaldir.exe"); if (k == null && !sessiz && !ben.Equals(yer, StringComparison.OrdinalIgnoreCase)) { File.Copy(ben, yer, true); Process.Start(yer, "/klasor \"" + Path.GetDirectoryName(ben) + "\""); return 0; }
#endif
        if (sessiz && yanlis) return 2;      /* bilinmeyen secenek: varsayilan klasore kurmak yerine dur */
        if (k == null) k = Is.Bul();
        if (sessiz) { try { if (kaldir) Is.Kaldir(k);
#if !KALDIR
            else { if (Is.Exe(k) != null && !Is.Surum10(Is.Exe(k))) return 3; Is.Kur(k, arac); }
#endif
            return 0; } catch (Dur x) { return x.Kod; } }
        GC.KeepAlive(arac); Application.EnableVisualStyles(); Application.SetCompatibleTextRenderingDefault(false); Application.Run(new Pencere(k)); return 0;
    }
}
