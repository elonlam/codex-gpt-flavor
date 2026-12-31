using System;
using System.Drawing;
using System.Drawing.Drawing2D;
using System.Drawing.Imaging;
using System.Drawing.Text;
using System.Runtime.InteropServices;
using System.Windows.Forms;

namespace AskChoice
{
    public class GlassForm : Form
    {
        [StructLayout(LayoutKind.Sequential)] struct POINT { public int X; public int Y; }
        [StructLayout(LayoutKind.Sequential)] struct SIZE { public int cx; public int cy; }
        [StructLayout(LayoutKind.Sequential, Pack = 1)]
        struct BLENDFUNCTION { public byte BlendOp; public byte BlendFlags; public byte SourceConstantAlpha; public byte AlphaFormat; }

        [DllImport("user32.dll")] static extern bool ShowWindow(IntPtr hWnd, int nCmdShow);
        [DllImport("user32.dll")] static extern bool SetForegroundWindow(IntPtr hWnd);
        [DllImport("user32.dll")] static extern IntPtr GetDC(IntPtr hWnd);
        [DllImport("user32.dll")] static extern int ReleaseDC(IntPtr hWnd, IntPtr hDC);
        [DllImport("gdi32.dll")] static extern IntPtr CreateCompatibleDC(IntPtr hdc);
        [DllImport("gdi32.dll")] static extern bool DeleteDC(IntPtr hdc);
        [DllImport("gdi32.dll")] static extern IntPtr SelectObject(IntPtr hdc, IntPtr hgdiobj);
        [DllImport("gdi32.dll")] static extern bool DeleteObject(IntPtr hObject);
        [DllImport("user32.dll", SetLastError = true)]
        static extern bool UpdateLayeredWindow(IntPtr hwnd, IntPtr hdcDst, ref POINT pptDst, ref SIZE psize, IntPtr hdcSrc, ref POINT pptSrc, int crKey, ref BLENDFUNCTION pblend, int dwFlags);

        static readonly Color Accent = Color.FromArgb(255, 209, 102);
        static readonly Color Fg = Color.FromArgb(250, 250, 253);
        static readonly Color Muted = Color.FromArgb(228, 232, 241);

        string header, question, tag, footerFmt;
        string[] labels, descs;
        int defIdx, timeoutSec;
        float s;
        int W, H, pad, innerW, headerY, qY, qH, footY;
        RectangleF[] rects;
        int hover = -1;
        DateTime deadline;
        int remaining;
        Timer timer;
        Font fHeader, fQ, fLabel, fDesc, fTag;
        Bitmap backdrop;
        Bitmap surface;
        public string Outcome = "skipped";
        public int Picked = -1;

        public GlassForm(string header, string question, string tag, string footerFmt, int timeoutSec, string[] labels, string[] descs, int defIdx)
        {
            this.header = header ?? ""; this.question = question ?? ""; this.tag = tag ?? ""; this.footerFmt = footerFmt ?? "";
            this.labels = labels; this.descs = descs; this.defIdx = defIdx; this.timeoutSec = timeoutSec;

            using (var g = Graphics.FromHwnd(IntPtr.Zero)) { s = g.DpiX / 96f; }
            if (s < 1f) s = 1f;

            fHeader = new Font("Microsoft YaHei UI", 9.2f, FontStyle.Regular, GraphicsUnit.Point);
            fQ = new Font("Microsoft YaHei UI", 12.5f, FontStyle.Bold, GraphicsUnit.Point);
            fLabel = new Font("Microsoft YaHei UI", 10f, FontStyle.Bold, GraphicsUnit.Point);
            fDesc = new Font("Microsoft YaHei UI", 8.8f, FontStyle.Regular, GraphicsUnit.Point);
            fTag = new Font("Microsoft YaHei UI", 8.2f, FontStyle.Bold, GraphicsUnit.Point);

            W = (int)(560 * s); pad = (int)(26 * s); innerW = W - 2 * pad;

            using (var mg = Graphics.FromHwnd(IntPtr.Zero))
            {
                qH = (int)Math.Ceiling(mg.MeasureString(question, fQ, innerW).Height);
            }

            int y = pad;
            headerY = y; if (!string.IsNullOrEmpty(header)) y += (int)(24 * s);
            qY = y; y += qH + (int)(12 * s);
            rects = new RectangleF[labels.Length];
            for (int i = 0; i < labels.Length; i++)
            {
                bool hasDesc = !string.IsNullOrWhiteSpace(descs[i]);
                int oh = hasDesc ? (int)(fLabel.Height + fDesc.Height + 20 * s) : (int)(fLabel.Height + 20 * s);
                rects[i] = new RectangleF(pad, y, innerW, oh);
                y += oh + (int)(8 * s);
            }
            footY = y + (int)(4 * s);
            y = footY + (int)(22 * s) + pad;
            H = y;

            FormBorderStyle = FormBorderStyle.None;
            StartPosition = FormStartPosition.CenterScreen;
            TopMost = true;
            ShowInTaskbar = true;
            Text = "ask";
            KeyPreview = true;
            BackColor = Color.FromArgb(16, 17, 22);
            ClientSize = new Size(W, H);

            remaining = timeoutSec;
            timer = new Timer();
            timer.Interval = 100;
            timer.Tick += delegate { Tick(); };
        }

        protected override CreateParams CreateParams
        {
            get
            {
                var cp = base.CreateParams;
                cp.ExStyle |= 0x00080000;
                return cp;
            }
        }

        static GraphicsPath RoundPath(RectangleF r, float rad)
        {
            var p = new GraphicsPath();
            float d = rad * 2;
            p.AddArc(r.X, r.Y, d, d, 180, 90);
            p.AddArc(r.Right - d, r.Y, d, d, 270, 90);
            p.AddArc(r.Right - d, r.Bottom - d, d, d, 0, 90);
            p.AddArc(r.X, r.Bottom - d, d, d, 90, 90);
            p.CloseFigure();
            return p;
        }

        protected override void OnLoad(EventArgs e)
        {
            base.OnLoad(e);
            BuildBackdrop();
        }

        void BuildBackdrop()
        {
            try
            {
                Rectangle b = this.Bounds;
                if (b.Width < 8 || b.Height < 8) return;
                using (var raw = new Bitmap(b.Width, b.Height, PixelFormat.Format32bppArgb))
                {
                    using (var g = Graphics.FromImage(raw)) { g.CopyFromScreen(b.Location, Point.Empty, b.Size); }
                    int sw = Math.Max(8, b.Width / 8), sh = Math.Max(8, b.Height / 8);
                    using (var small = new Bitmap(sw, sh, PixelFormat.Format32bppArgb))
                    using (var mid = new Bitmap(sw, sh, PixelFormat.Format32bppArgb))
                    {
                        using (var g = Graphics.FromImage(small)) { g.InterpolationMode = InterpolationMode.HighQualityBilinear; g.PixelOffsetMode = PixelOffsetMode.HighQuality; g.DrawImage(raw, new Rectangle(0, 0, sw, sh)); }
                        using (var g = Graphics.FromImage(mid)) { g.InterpolationMode = InterpolationMode.HighQualityBilinear; g.PixelOffsetMode = PixelOffsetMode.HighQuality; g.DrawImage(small, new Rectangle(0, 0, sw, sh)); }
                        var big = new Bitmap(b.Width, b.Height, PixelFormat.Format32bppArgb);
                        using (var g = Graphics.FromImage(big))
                        {
                            g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                            g.PixelOffsetMode = PixelOffsetMode.HighQuality;
                            g.DrawImage(mid, new Rectangle(0, 0, b.Width, b.Height));
                        }
                        backdrop = big;
                    }
                }
            }
            catch { backdrop = null; }
        }

        protected override void OnShown(EventArgs e)
        {
            base.OnShown(e);
            ShowWindow(Handle, 5);
            SetForegroundWindow(Handle);
            deadline = DateTime.UtcNow.AddSeconds(timeoutSec);
            remaining = timeoutSec;
            Render();
            timer.Start();
        }

        protected override void OnFormClosing(FormClosingEventArgs e)
        {
            timer.Stop();
            base.OnFormClosing(e);
        }

        void Tick()
        {
            double left = (deadline - DateTime.UtcNow).TotalSeconds;
            if (left <= 0) { timer.Stop(); Picked = defIdx; Outcome = "timeout"; Close(); return; }
            int secs = (int)Math.Ceiling(left);
            if (secs != remaining) { remaining = secs; Render(); }
        }

        protected override void OnPaintBackground(PaintEventArgs e) { }
        protected override void OnPaint(PaintEventArgs e) { }

        void Render()
        {
            if (surface == null) surface = new Bitmap(W, H, PixelFormat.Format32bppPArgb);
            using (var g = Graphics.FromImage(surface))
            {
                g.Clear(Color.FromArgb(0, 0, 0, 0));
                g.SmoothingMode = SmoothingMode.AntiAlias;
                g.InterpolationMode = InterpolationMode.HighQualityBicubic;
                g.PixelOffsetMode = PixelOffsetMode.HighQuality;
                g.TextRenderingHint = TextRenderingHint.AntiAliasGridFit;

                float rad = 24 * s;
                using (var path = RoundPath(new RectangleF(0, 0, W, H), rad))
                {
                    g.SetClip(path);
                    if (backdrop != null) g.DrawImage(backdrop, 0.0f, 0.0f, W, H);
                    else { using (var solid = new SolidBrush(Color.FromArgb(238, 18, 20, 28))) g.FillPath(solid, path); }
                    using (var tint = new LinearGradientBrush(new PointF(0, 0), new PointF(0, H), Color.FromArgb(118, 20, 22, 32), Color.FromArgb(150, 14, 16, 26)))
                    {
                        g.FillPath(tint, path);
                    }
                    g.ResetClip();
                }
                using (var op = new Pen(Color.FromArgb(70, 255, 255, 255), Math.Max(1f, s)))
                using (var bp = RoundPath(new RectangleF(0.5f, 0.5f, W - 1f, H - 1f), rad))
                    g.DrawPath(op, bp);

                using (var brAccent = new SolidBrush(Accent))
                using (var brFg = new SolidBrush(Fg))
                using (var brMuted = new SolidBrush(Muted))
                {
                    if (!string.IsNullOrEmpty(header))
                        g.DrawString(header, fHeader, brAccent, pad - 1, headerY - 2 * s);
                    g.DrawString(question, fQ, brFg, new RectangleF(pad - 2, qY - 2 * s, innerW + 4, qH + 10 * s));

                    for (int i = 0; i < rects.Length; i++)
                    {
                        var r = rects[i];
                        bool isDef = i == defIdx;
                        bool isHov = i == hover;
                        bool hasDesc = !string.IsNullOrWhiteSpace(descs[i]);
                        Color fill = isHov ? Color.FromArgb(62, 255, 224, 156) : (isDef ? Color.FromArgb(34, 255, 209, 102) : Color.FromArgb(34, 255, 255, 255));
                        Color edge = isHov ? Color.FromArgb(235, 255, 209, 102) : (isDef ? Color.FromArgb(155, 255, 209, 102) : Color.FromArgb(52, 255, 255, 255));
                        using (var br = new SolidBrush(fill))
                        using (var pen = new Pen(edge, Math.Max(1f, s)))
                        using (var path = RoundPath(r, 14 * s))
                        {
                            g.FillPath(br, path);
                            g.DrawPath(pen, path);
                        }
                        float tx = r.X + 16 * s;
                        float lh = fLabel.GetHeight(g);
                        float dh = hasDesc ? fDesc.GetHeight(g) : 0f;
                        float ty = r.Y + (r.Height - (lh + dh)) / 2f;
                        g.DrawString(labels[i], fLabel, brFg, tx - 1, ty - 2);
                        if (hasDesc) g.DrawString(descs[i], fDesc, brMuted, tx - 1, ty + lh - 2);
                        if (isDef && !string.IsNullOrEmpty(tag))
                        {
                            using (var sf = new StringFormat { Alignment = StringAlignment.Far })
                                g.DrawString(tag, fTag, brAccent, new RectangleF(r.Right - 104 * s, ty - 1, 86 * s, lh + 2), sf);
                        }
                    }

                    string ft = string.Format(footerFmt, remaining, labels[defIdx]);
                    g.DrawString(ft, fDesc, brMuted, pad - 1, footY - 1);
                }
            }
            Present();
        }

        void Present()
        {
            IntPtr screenDc = GetDC(IntPtr.Zero);
            IntPtr memDc = CreateCompatibleDC(screenDc);
            IntPtr hBmp = surface.GetHbitmap(Color.FromArgb(0, 0, 0, 0));
            IntPtr old = SelectObject(memDc, hBmp);
            var top = new POINT { X = Left, Y = Top };
            var size = new SIZE { cx = W, cy = H };
            var src = new POINT { X = 0, Y = 0 };
            var blend = new BLENDFUNCTION { BlendOp = 0, BlendFlags = 0, SourceConstantAlpha = 255, AlphaFormat = 1 };
            UpdateLayeredWindow(Handle, screenDc, ref top, ref size, memDc, ref src, 0, ref blend, 2);
            SelectObject(memDc, old);
            DeleteObject(hBmp);
            DeleteDC(memDc);
            ReleaseDC(IntPtr.Zero, screenDc);
        }

        int HitTest(Point p)
        {
            for (int i = 0; i < rects.Length; i++) if (rects[i].Contains(p)) return i;
            return -1;
        }

        protected override void OnMouseMove(MouseEventArgs e)
        {
            base.OnMouseMove(e);
            int h = HitTest(e.Location);
            if (h != hover) { hover = h; Cursor = h >= 0 ? Cursors.Hand : Cursors.Default; Render(); }
        }

        protected override void OnMouseLeave(EventArgs e)
        {
            base.OnMouseLeave(e);
            if (hover != -1) { hover = -1; Cursor = Cursors.Default; Render(); }
        }

        protected override void OnMouseClick(MouseEventArgs e)
        {
            base.OnMouseClick(e);
            int h = HitTest(e.Location);
            if (h >= 0) { Picked = h; Outcome = "picked"; timer.Stop(); Close(); }
        }

        protected override void OnKeyDown(KeyEventArgs e)
        {
            base.OnKeyDown(e);
            if (e.KeyCode == Keys.Escape) { timer.Stop(); Picked = -1; Outcome = "skipped"; Close(); }
        }

        public string WriteResult()
        {
            string label = "", desc = "";
            if (Picked >= 0 && Picked < labels.Length) { label = labels[Picked]; desc = descs[Picked] ?? ""; }
            string json = "{\"outcome\":\"" + Outcome + "\",\"index\":" + Picked + ",\"label\":\"" + Esc(label) + "\",\"desc\":\"" + Esc(desc) + "\",\"timeoutSeconds\":" + timeoutSec + "}";
            return json;
        }

        static string Esc(string t)
        {
            return (t ?? "").Replace("\\", "\\\\").Replace("\"", "\\\"").Replace("\r", "\\r").Replace("\n", "\\n");
        }

        protected override void Dispose(bool disposing)
        {
            if (disposing)
            {
                if (backdrop != null) { backdrop.Dispose(); backdrop = null; }
                if (surface != null) { surface.Dispose(); surface = null; }
            }
            base.Dispose(disposing);
        }
    }

    public static class UI
    {
        [DllImport("user32.dll")] static extern bool SetProcessDPIAware();

        public static string Run(string header, string question, string tag, string footerFmt, int timeout, string[] labels, string[] descs, int defIdx)
        {
            try { SetProcessDPIAware(); } catch { }
            Application.EnableVisualStyles();
            using (var f = new GlassForm(header, question, tag, footerFmt, timeout, labels, descs, defIdx))
            {
                Application.Run(f);
                return f.WriteResult();
            }
        }
    }
}