using System;
using System.Collections.Generic;
using System.Numerics;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Totals of a card for a set of ready keyword layers (Card.total_* with the keyword flags).</summary>
    public static class CardTotals
    {
        public static uint Bit(EffectCondition c) => 1u << (int)c;
        private static bool Active(EffectLayer layer, uint mask) => layer.Condition == EffectCondition.Always || (mask & Bit(layer.Condition)) != 0;

        public static bool HasLayer(CardDefinition card, EffectCondition c)
        {
            if (card.Effects != null) foreach (var e in card.Effects) if (e.Condition == c) return true;
            return c == EffectCondition.Combo && card.ComboBlock > 0 || c == EffectCondition.Endure && card.EndureStrength > 0;
        }
        /// <summary>The flags the card can use (``combo and bool(card.combo_effects())``…).</summary>
        public static uint Normalize(CardDefinition card, uint mask)
        {
            uint m = 0;
            for (var c = EffectCondition.Combo; c <= EffectCondition.Endure; c++)
                if ((mask & Bit(c)) != 0 && HasLayer(card, c)) m |= Bit(c);
            return m;
        }
        public static BigInteger Damage(CardDefinition card, uint mask = 0)
        {
            if (card.Effects == null) return card.Damage.Value;
            BigInteger d = 0; foreach (var l in card.Effects) if (Active(l, mask)) d += l.Damage; return d;
        }
        public static long Block(CardDefinition card, uint mask = 0)
        {
            if (card.Effects == null) return card.Block + ((mask & Bit(EffectCondition.Combo)) != 0 ? card.ComboBlock : 0);
            long b = 0; foreach (var l in card.Effects) if (Active(l, mask)) b += l.Block; return b;
        }
        public static int Draw(CardDefinition card, uint mask = 0)
        {
            if (card.Effects == null) return card.Draw;
            var d = 0; foreach (var l in card.Effects) if (Active(l, mask)) d += l.Draw; return d;
        }
        public static int Mana(CardDefinition card, uint mask = 0)
        {
            if (card.Effects == null) return card.ManaGain;
            var d = 0; foreach (var l in card.Effects) if (Active(l, mask)) d += l.Mana; return d;
        }
    }

    /// <summary>What a card shows besides its own data: the draw_card keyword arguments.</summary>
    public struct CardShow
    {
        public bool Unaffordable;
        public BigInteger BonusDamage;
        public long BonusBlock;
        /// <summary>Ready keyword layers (bits of <see cref="EffectCondition"/>).</summary>
        public uint Ready;
        public int? Cost;
        /// <summary>Part of the cost will be paid with life (Moneda de Sangre): the number is red.</summary>
        public bool Blood;
        public static CardShow With(BigInteger bonusDamage, long bonusBlock) => new CardShow { BonusDamage = bonusDamage, BonusBlock = bonusBlock };
    }

    /// <summary>
    /// ui/card_widget.py: rarity frame + illustration + dynamic text. The static face is composed once
    /// into an offscreen surface keyed by every value it shows (LRU), then drawn as one quad — moved,
    /// scaled and tilted for free on the GPU; chroma sheen, auras and ready effects animate on top.
    /// </summary>
    public static class CardWidget
    {
        public const int CardW = 140, CardH = 194;
        public static readonly Rgba[] RarityColors = { new Rgba(170, 160, 150), new Rgba(170, 160, 150), new Rgba(80, 200, 110), new Rgba(80, 150, 240), new Rgba(180, 90, 240), new Rgba(245, 175, 40) };
        public static Rgba RarityColor(int rarity) => RarityColors[Math.Max(1, Math.Min(5, rarity))];

        private static readonly Dictionary<string, (Rgba dark, Rgba light)> TypeBackdrop = new Dictionary<string, (Rgba, Rgba)>
        {
            ["ATTACK"] = (new Rgba(70, 18, 22), new Rgba(150, 44, 40)), ["SKILL"] = (new Rgba(16, 30, 66), new Rgba(44, 90, 150)),
            ["POWER"] = (new Rgba(40, 16, 64), new Rgba(110, 56, 160)), ["WEAPON"] = (new Rgba(52, 34, 16), new Rgba(140, 96, 44)), ["STATUS"] = (new Rgba(26, 36, 14), new Rgba(82, 110, 34)),
        };
        private static readonly Rgba InkDark = new Rgba(34, 24, 18), InkLight = new Rgba(236, 230, 214), ManaInk = new Rgba(200, 230, 255),
            AtkInk = new Rgba(255, 150, 120), DefInk = new Rgba(150, 210, 255), BonusInk = new Rgba(140, 240, 140), Hole = new Rgba(18, 16, 24);
        public static readonly Dictionary<string, string> ElementIcon = new Dictionary<string, string> { ["Fuego"] = "fire", ["Agua"] = "water", ["Tierra"] = "earth", ["Aire"] = "air" };
        private static readonly Dictionary<string, (Rgba dark, Rgba mid, Rgba motif)> ElementBackdrop = new Dictionary<string, (Rgba, Rgba, Rgba)>
        {
            ["Fuego"] = (new Rgba(70, 16, 12), new Rgba(150, 44, 22), new Rgba(250, 150, 60)),
            ["Agua"] = (new Rgba(12, 30, 72), new Rgba(32, 82, 152), new Rgba(120, 190, 250)),
            ["Tierra"] = (new Rgba(42, 28, 16), new Rgba(98, 68, 38), new Rgba(40, 24, 14)),
            ["Aire"] = (new Rgba(24, 52, 62), new Rgba(62, 122, 134), new Rgba(190, 240, 245)),
        };
        private static readonly Dictionary<string, string> TypeIcon = new Dictionary<string, string> { ["ATTACK"] = "damage", ["SKILL"] = "block", ["POWER"] = "ritual", ["WEAPON"] = "attack_3" };

        // ------------------------------------------------------------------ zones
        private struct Zone { public double X0, Y0, X1, Y1, Cx, Cy, R; }
        private static Dictionary<string, Zone> zones;
        private static readonly Dictionary<int, Zone> artZones = new Dictionary<int, Zone>();

        private static Zone ReadZone(Dictionary<string, object> z)
        {
            double N(string k) => z.ContainsKey(k) ? Json.Num(z[k]) : 0;
            return new Zone { X0 = N("x0"), Y0 = N("y0"), X1 = N("x1"), Y1 = N("y1"), Cx = N("cx"), Cy = N("cy"), R = N("r") };
        }
        private static Zone Z(Art art, string name)
        {
            if (zones == null)
            {
                zones = new Dictionary<string, Zone>();
                foreach (var pair in Json.Obj(art.CardLayout.Get("zones"))) zones[pair.Key] = ReadZone(Json.Obj(pair.Value));
            }
            return zones[name];
        }
        private static Zone ArtZone(Art art, int rarity)
        {
            if (!artZones.TryGetValue(rarity, out var z))
            {
                var (x0, y0, x1, y1) = art.CardArtZone(rarity);
                artZones[rarity] = z = new Zone { X0 = x0, Y0 = y0, X1 = x1, Y1 = y1 };
            }
            return z;
        }
        private static IRect ZRect(Zone z, int w, int h) =>
            new IRect(MathX.Round(z.X0 * w), MathX.Round(z.Y0 * h), MathX.Round((z.X1 - z.X0) * w), MathX.Round((z.Y1 - z.Y0) * h));
        private static (int cx, int cy, int r) ZCircle(Zone z, int w, int h) => (MathX.Round(z.Cx * w), MathX.Round(z.Cy * h), Math.Max(2, MathX.Round(z.R * w)));

        // ------------------------------------------------------------------ text
        private static string FitText(string text, FontFace font, int maxW)
        {
            if (font.Width(text) <= maxW) return text;
            while (text.Length > 1 && font.Width(text + "…") > maxW) text = text.Substring(0, text.Length - 1);
            return text + "…";
        }

        public static string TypeOf(GameContext g, CardDefinition card)
        {
            if (card.IsFusion) return CardDesign.TypeName(card.Kind);
            var info = g.Data?.Cards.TryGetValue(card.Id, out var i) == true ? i : null;
            if (info != null) return info.Id == StrategyContent.BrokenSpell ? g.Data.Card(card).Type : info.Type;
            switch (card.Kind) { case CardKind.Power: return "POWER"; case CardKind.Status: return "STATUS"; case CardKind.Attack: return "ATTACK"; default: return "SKILL"; }
        }

        private static readonly (string key, EffectCondition cond, string active, string label)[] KeywordLines =
        {
            ("combo", EffectCondition.Combo, "¡Combo activo!", "Combo"), ("singular", EffectCondition.Singular, "¡Singular activo!", "Singular"),
            ("void", EffectCondition.Void, "¡Vacío activo!", "Vacío"), ("spoil", EffectCondition.Spoil, "¡Despojo activo!", "Despojo"),
            ("reaction", EffectCondition.Reaction, "¡Reacción!", "Reacción"), ("fury", EffectCondition.Fury, "¡Furia activa!", "Furia"),
            ("endure", EffectCondition.Endure, "¡Aguante activo!", "Aguante"),
        };

        /// <summary>_ability_lines: Spanish effect lines from the card data (effective values), at most 4.</summary>
        public static List<string> AbilityLines(GameContext g, CardDefinition card, BigInteger damage, long block, uint mask)
        {
            var lines = new List<string>();
            var info = g.Data?.Card(card);
            var type = TypeOf(g, card);
            var draw = CardTotals.Draw(card, mask); var mana = CardTotals.Mana(card, mask);
            if (type == "ATTACK" && damage > 0) lines.Add("Inflige " + Numbers.FormatInt(damage) + " de daño.");
            if (block > 0) lines.Add("Gana " + Numbers.FormatInt(block) + " de escudo.");
            if (draw > 0) lines.Add("Roba " + draw + " carta" + (draw > 1 ? "s" : "") + ".");
            if (mana > 0) lines.Add("+" + mana + " de maná.");
            var anyText = false;
            if (info?.FaceTexts != null)
                foreach (var text in info.FaceTexts)
                {
                    if (string.IsNullOrEmpty(text)) continue;
                    anyText = true;
                    lines.Add(char.ToUpperInvariant(text[0]) + text.Substring(1) + (text.EndsWith(".") ? "" : "."));
                }
            var turnLine = TurnPartLine(info, card);
            if (type == "POWER" && !anyText && turnLine == null) lines.Add("Poder permanente.");
            foreach (var (key, cond, active, label) in KeywordLines)
            {
                if (info == null || !info.KeywordText.TryGetValue(key, out var kt)) continue;
                lines.Add((mask & CardTotals.Bit(cond)) != 0 ? active : label + ": " + kt + ".");
            }
            if (turnLine != null) lines.Add(turnLine);
            var cap = card.IsFusion ? MaxFusedLines : 4;   // a fused card says what all its parts do (smaller letters if needed)
            if (lines.Count > cap) lines.RemoveRange(cap, lines.Count - cap);
            return lines;
        }

        /// <summary>Lines a fused card may show (the explanation always has everything).</summary>
        public const int MaxFusedLines = 10;

        /// <summary>A fused power's attack or skill part, on a random enemy: "Al jugarla y cada turno, al azar: …".</summary>
        public const string TurnPartPrefix = "Al jugarla y cada turno, al azar: ";
        public static string TurnPartLine(CardInfo info, CardDefinition card)
        {
            var part = card?.TurnPart; if (part == null) return null;
            var bits = new List<string>();
            var damage = CardTotals.Damage(part); var block = CardTotals.Block(part); var draw = CardTotals.Draw(part); var mana = CardTotals.Mana(part);
            if (damage > 0) bits.Add("inflige " + Numbers.FormatInt(damage) + " de daño");
            if (block > 0) bits.Add("gana " + Numbers.FormatInt(block) + " de escudo");
            if (draw > 0) bits.Add("roba " + draw);
            if (mana > 0) bits.Add("+" + mana + " de maná");
            foreach (var l in part.Effects)
                if (l.Condition == EffectCondition.Always && l.Element.HasValue && l.Stacks > 0)
                    bits.Add("aplica " + l.Stacks + " de " + ElementPreview.Name(l.Element.Value) + (l.AllEnemies ? " a todos" : ""));
            if (info?.TurnTexts != null) bits.AddRange(info.TurnTexts);
            return TurnPartPrefix + (bits.Count > 0 ? string.Join("; ", bits) : "su efecto") + ".";
        }

        // ------------------------------------------------------------------ face cache
        private struct FaceKey : IEquatable<FaceKey>
        {
            public string Id, Name, Variant; public int Rarity, ShownCost, PrintedCost, W, H; public BigInteger Damage; public long Block;
            public bool BoostD, BoostB, Affordable, Blood, Upgraded; public uint Mask; public ChromaKind Chroma;
            /// <summary>The art window is left transparent: an animated illustration is drawn behind the face.</summary>
            public bool Hollow;
            /// <summary>Texels per layout pixel: the face is laid out at (W, H) and rendered <c>Res</c> times larger,
            /// so a card drawn bigger than its layout (hovered, aimed) keeps exactly the same text, only sharper.</summary>
            public int Res;
            public bool Equals(FaceKey o) => Id == o.Id && Name == o.Name && Variant == o.Variant && Rarity == o.Rarity && ShownCost == o.ShownCost && PrintedCost == o.PrintedCost && W == o.W && H == o.H
                && Damage == o.Damage && Block == o.Block && BoostD == o.BoostD && BoostB == o.BoostB && Affordable == o.Affordable && Blood == o.Blood && Upgraded == o.Upgraded && Mask == o.Mask && Chroma == o.Chroma
                && Hollow == o.Hollow && Res == o.Res;
            public override bool Equals(object obj) => obj is FaceKey o && Equals(o);
            public override int GetHashCode()
            {
                unchecked
                {
                    var h = Id.GetHashCode() * 31 + Name.GetHashCode();
                    h = h * 31 + ShownCost; h = h * 31 + W; h = h * 31 + H * 7 + Rarity; h = h * 31 + Damage.GetHashCode(); h = h * 31 + Block.GetHashCode();
                    h = h * 31 + (int)Mask; h = h * 31 + (int)Chroma; h = h * 31 + (Affordable ? 1 : 0) + (BoostD ? 2 : 0) + (BoostB ? 4 : 0) + (Upgraded ? 8 : 0) + (Hollow ? 16 : 0) + (Blood ? 32 : 0);
                    h = h * 31 + Res; h = h * 31 + Variant.GetHashCode();
                    return h;
                }
            }
        }
        private sealed class FaceEntry { public FaceKey Key; public Tex Texture; public int LastFrame; public LinkedListNode<FaceEntry> Node; }
        private const int CacheMax = 96;
        private static readonly Dictionary<FaceKey, FaceEntry> faces = new Dictionary<FaceKey, FaceEntry>();
        private static readonly LinkedList<FaceEntry> lru = new LinkedList<FaceEntry>();
        private static readonly Dictionary<(int, int), Stack<Tex>> spareTargets = new Dictionary<(int, int), Stack<Tex>>();
        private static int targetSerial;
        private static IRenderBackend cacheOwner;   // the surfaces belong to the backend that made them

        public static int CachedFaces => faces.Count;

        /// <summary>A new backend (a new game or test boot) cannot use the old one's surfaces: their ids now name other
        /// textures. Forget them (the old backend owns and frees them).</summary>
        private static void AdoptBackend(Canvas canvas)
        {
            if (ReferenceEquals(cacheOwner, canvas.Backend)) return;
            faces.Clear(); lru.Clear(); spareTargets.Clear();
            cacheOwner = canvas.Backend;
        }

        private static Tex RentTarget(Canvas canvas, int w, int h)
        {
            if (spareTargets.TryGetValue((w, h), out var pool) && pool.Count > 0) return pool.Pop();
            return canvas.Backend.CreateTarget("card_face_" + targetSerial++, w, h);
        }
        private static void Evict(Canvas canvas)
        {
            var node = lru.First;
            while (faces.Count > CacheMax && node != null)
            {
                var next = node.Next;
                var e = node.Value;
                if (e.LastFrame != canvas.FrameIndex) // never recycle a surface already drawn this frame
                {
                    lru.Remove(node); faces.Remove(e.Key);
                    var size = (e.Texture.Width, e.Texture.Height);
                    if (!spareTargets.TryGetValue(size, out var pool)) spareTargets[size] = pool = new Stack<Tex>();
                    if (pool.Count < 8) pool.Push(e.Texture); else canvas.Backend.ReleaseTarget(e.Texture);
                }
                node = next;
            }
        }

        /// <summary>render_card_surface: the static face at (w, h), composed once and cached (an animated illustration shows its still frame).</summary>
        public static Sprite Face(GameContext g, CardDefinition card, in CardShow show, int w = CardW, int h = CardH) => ComposeFace(g, card, show, w, h, false, 1);

        /// <summary>The face laid out at (w, h) and rendered <paramref name="res"/> times larger (a sprite of w·res × h·res
        /// texels): drawn at any size up to that it shows the same lines, numbers and fonts as the (w, h) face.</summary>
        public static Sprite Face(GameContext g, CardDefinition card, in CardShow show, int w, int h, int res) => ComposeFace(g, card, show, w, h, false, Math.Max(1, res));

        /// <summary>The face with a transparent art window, for <see cref="Draw"/> and <see cref="DrawAt"/> to put an animation behind.</summary>
        private static Sprite HollowFace(GameContext g, CardDefinition card, in CardShow show, int w, int h, int res = 1) => ComposeFace(g, card, show, w, h, true, res);

        /// <summary>Most texels per layout pixel a face is rendered with (a card is never shown more than twice its layout).</summary>
        public const int MaxRes = 2;

        /// <summary>Render resolution for a face laid out at <paramref name="layoutW"/> px and shown <paramref name="shownW"/> px wide:
        /// 1 when shown at its size or smaller, 2 when shown bigger (the text is magnified from a ×2 render, never re-laid out).</summary>
        public static int ResFor(int layoutW, int shownW) => shownW > layoutW ? MaxRes : 1;

        private static Sprite ComposeFace(GameContext g, CardDefinition card, in CardShow show, int w, int h, bool hollow, int res)
        {
            var canvas = g.Canvas;
            var mask = CardTotals.Normalize(card, show.Ready);
            var rawDamage = CardTotals.Damage(card, mask); var rawBlock = CardTotals.Block(card, mask);
            var damage = rawDamage > 0 ? rawDamage + show.BonusDamage : BigInteger.Zero;
            var block = rawBlock > 0 ? rawBlock + show.BonusBlock : 0;
            var comboDmg = mask != 0 && rawDamage > CardTotals.Damage(card);
            var comboBlk = mask != 0 && rawBlock > CardTotals.Block(card);
            var key = new FaceKey
            {
                Id = card.Id, Name = card.Name, Variant = GameData.VariantOf(card), Rarity = card.Rarity, ShownCost = show.Cost ?? card.Cost, PrintedCost = card.Cost, W = w, H = h, Damage = damage, Block = block,
                BoostD = show.BonusDamage > 0 || comboDmg, BoostB = show.BonusBlock > 0 || comboBlk, Affordable = !show.Unaffordable, Blood = show.Blood, Upgraded = card.Upgraded, Mask = mask, Chroma = card.Chroma,
                Hollow = hollow, Res = res,
            };
            AdoptBackend(canvas);
            if (faces.TryGetValue(key, out var hit))
            {
                hit.LastFrame = canvas.FrameIndex;
                lru.Remove(hit.Node); lru.AddLast(hit.Node);
                return new Sprite(hit.Texture);
            }
            var tex = RentTarget(canvas, w * res, h * res);
            canvas.BeginTarget(tex);
            if (res > 1) canvas.PushTransform(Mat2D.Scale(res, res));    // lay out in face pixels, render in texels
            Compose(g, card, key, mask);
            if (res > 1) canvas.PopTransform();
            canvas.EndTarget();
            var entry = new FaceEntry { Key = key, Texture = tex, LastFrame = canvas.FrameIndex };
            entry.Node = lru.AddLast(entry);
            faces[key] = entry;
            if (faces.Count > CacheMax) Evict(canvas);
            return new Sprite(tex);
        }

        private static void Compose(GameContext g, CardDefinition card, FaceKey key, uint mask)
        {
            var canvas = g.Canvas; var art = g.Art; var fonts = g.Fonts; var data = g.Data;
            int w = key.W, h = key.H;
            var info = data?.Card(card);
            var type = TypeOf(g, card);
            if (!key.Affordable) canvas.PushTint(new Rgba(150, 150, 150));

            // 1. illustration window over a type backdrop (hollow faces leave it transparent for an animation)
            var artRect = ZRect(ArtZone(art, card.Rarity), w, h).Inflate(4, 4);
            if (!key.Hollow)
            {
                DrawTypeBackdrop(canvas, type, artRect);
                var ownArt = art.HasCardArt(card.Id) || CardArtAnimations.For(art, card.Id) != null;
                var badges = info?.Badges ?? Array.Empty<string>();
                if (card.IsFusion) DrawFusedIllustration(canvas, art, card, artRect);
                else if (badges.Length > 0 && !ownArt) DrawElementArt(canvas, art, badges, type, artRect);
                else DrawIllustration(canvas, art, card.Id, type, artRect);
            }

            // 2. dark discs behind the see-through circles
            foreach (var name in new[] { "mana", "attack", "block" })
            {
                var (cx, cy, r) = ZCircle(Z(art, name), w, h);
                canvas.Circle(cx, cy, r + 1, Hole);
            }

            // 3. rarity frame (gilded for chromas)
            var frameKey = Json.Str(Json.Obj(Json.Obj(art.CardLayout.Get("frames")).Get(Art.RarityKey(card.Rarity))).Get("file"));
            if (card.Chroma != ChromaKind.None) frameKey += "_" + ChromaFx.Suffix(card.Chroma);
            canvas.BlitRect(new Sprite(art.Texture(frameKey)), new RectF(0, 0, w, h), Rgba.White);
            DrawElementChips(canvas, g, info, artRect.Inflate(-4, -4));

            // 4. text
            {
                var (cx, cy, r) = ZCircle(Z(art, "mana"), w, h);
                var manaCol = key.Affordable ? ManaInk : new Rgba(235, 80, 80);
                if (key.Affordable && key.ShownCost < card.Cost) manaCol = new Rgba(110, 235, 130);
                if (key.Affordable && key.Blood) manaCol = new Rgba(255, 92, 92);
                var font = fonts.Get(Math.Max(10, MathX.Round(r * 2.1)));
                var text = UniqueContent.SpendsAllMana(card) ? "X" : UniqueContent.Unplayable(card.Id) ? "-" : key.ShownCost.ToString();   // X: all the mana she has
                var tw = font.Width(text) + 2; var th = font.Height + 2;
                Txt.OutlinedCross(canvas, font, text, cx - tw / 2, cy - th / 2, manaCol);
            }
            {
                var nameRect = ZRect(Z(art, "name"), w, h);
                var size = Math.Max(8, MathX.Round(nameRect.H * 0.78));
                var font = fonts.Bold(size);
                while (size > 7 && font.Width(card.Name) > nameRect.W - 4) { size--; font = fonts.Bold(size); }
                if (font.Width(card.Name) > nameRect.W - 4) font = fonts.Tiny(8 * Math.Max(1, nameRect.H / 13));
                var text = FitText(card.Name, font, nameRect.W - 4);
                var tw = font.Width(text);
                font.Draw(canvas, text, nameRect.CenterX - tw / 2, nameRect.CenterY - font.Height / 2, InkDark);
            }
            var textRect = ZRect(Z(art, "text"), w, h);
            if (card.Chroma != ChromaKind.None)
            {
                var st = ChromaFx.Style(card.Chroma);
                var casts = card.CastCount;
                var label = st.Name.ToUpperInvariant() + (casts > 1 ? "  x" + casts : "");
                var font = fonts.Get(Math.Max(7, MathX.Round(h * 0.048)));
                var pw = font.Width(label) + 2; var ph = font.Height + 2;
                Txt.OutlinedCross(canvas, font, label, textRect.CenterX - pw / 2, textRect.Bottom - ph, st.Bright, st.Dark);
                textRect = new IRect(textRect.X, textRect.Y, textRect.W, Math.Max(1, textRect.H - ph));
            }
            var lines = AbilityLines(g, card, key.Damage, key.Block, mask);
            if (lines.Count > 0 && data != null)
            {
                var font = fonts.Bold(Math.Max(8, MathX.Round(h * 0.052)));
                var wrapped = new List<RichLine>();
                foreach (var raw in lines) wrapped.AddRange(RichText.Lines(data.Glossary, raw, font, textRect.W, InkLight));
                if (card.IsFusion && wrapped.Count > Math.Max(1, textRect.H / font.LineSize))
                {
                    // a fused card with more to say than fits: the narrow pixel face of the same size
                    var small = fonts.Tiny(Math.Max(8, MathX.Round(h * 0.052)));
                    var again = new List<RichLine>();
                    foreach (var raw in lines) again.AddRange(RichText.Lines(data.Glossary, raw, small, textRect.W, InkLight));
                    if (again.Count * small.LineSize < wrapped.Count * font.LineSize) { font = small; wrapped = again; }
                }
                var lineH = font.LineSize;
                var maxLines = Math.Max(1, textRect.H / lineH);
                var truncated = wrapped.Count > maxLines;
                if (truncated) wrapped.RemoveRange(maxLines, wrapped.Count - maxLines);
                var y = textRect.CenterY - wrapped.Count * lineH / 2;
                for (var i = 0; i < wrapped.Count; i++)
                {
                    var line = wrapped[i];
                    if (truncated && i == wrapped.Count - 1)
                    {
                        var dotsW = font.Width("…");
                        var keep = Math.Min(line.Width, textRect.W - dotsW);
                        var jw = keep + dotsW; var x = textRect.CenterX - jw / 2;
                        PushFaceClip(canvas, new RectF(x, y, keep, line.Height));
                        line.Draw(canvas, x, y);
                        canvas.PopClip();
                        font.Draw(canvas, "…", x + keep, y, InkLight);
                    }
                    else line.Draw(canvas, textRect.CenterX - line.Width / 2, y);
                    y += lineH;
                }
            }
            foreach (var (zone, isDamage) in new[] { ("attack", true), ("block", false) })
            {
                var value = isDamage ? key.Damage : new BigInteger(key.Block);
                if (value <= 0) continue;
                var (cx, cy, r) = ZCircle(Z(art, zone), w, h);
                var txt = Numbers.FormatInt(value);
                var size = Math.Max(8, MathX.Round(r * (txt.Length <= 2 ? 2.0 : txt.Length == 3 ? 1.5 : 1.2)));
                var font = fonts.Bold(size);
                var boosted = isDamage ? key.BoostD : key.BoostB;
                var tw = font.Width(txt) + 2; var th = font.Height + 2;
                Txt.OutlinedCross(canvas, font, txt, cx - tw / 2, cy - th / 2, boosted ? BonusInk : isDamage ? AtkInk : DefInk);
            }
            if (!key.Affordable) canvas.PopTint();
        }

        /// <summary>Canvas clips are in target pixels: map a clip given in face pixels through the layout scale.</summary>
        private static void PushFaceClip(Canvas canvas, RectF r)
        {
            var (x0, y0) = canvas.Transform.Apply(r.X, r.Y); var (x1, y1) = canvas.Transform.Apply(r.Right, r.Bottom);
            canvas.PushClip(new RectF(Math.Min(x0, x1), Math.Min(y0, y1), Math.Abs(x1 - x0), Math.Abs(y1 - y0)));
        }

        private static void DrawTypeBackdrop(Canvas canvas, string type, IRect r)
        {
            var (dark, light) = TypeBackdrop.TryGetValue(type, out var c) ? c : (new Rgba(30, 30, 40), new Rgba(70, 70, 90));
            const int bands = 6;
            for (var i = 0; i < bands; i++)
            {
                var t = i / (double)(bands - 1);
                var k = 1 - Math.Abs(t - 0.45) * 1.6;
                var col = new Rgba(MathX.Round(dark.R + (light.R - dark.R) * k), MathX.Round(dark.G + (light.G - dark.G) * k), MathX.Round(dark.B + (light.B - dark.B) * k));
                var y0 = MathX.Round(i * r.H / (double)bands);
                canvas.Fill(new RectF(r.X, r.Y + y0, r.W, MathX.Round((i + 1) * r.H / (double)bands) - y0), col);
            }
        }

        private static void DrawIllustration(Canvas canvas, Art art, string cardId, string type, IRect r)
        {
            var anim = CardArtAnimations.For(art, cardId);
            if (anim != null || art.HasCardArt(cardId))
            {
                var s = anim != null ? anim.Frame(anim.Still) : art.CardArt(cardId);
                var k = Math.Max(r.W / (double)s.W, r.H / (double)s.H);
                int bw = Math.Max(r.W, MathX.Round(s.W * k)), bh = Math.Max(r.H, MathX.Round(s.H * k));
                int ox = (bw - r.W) / 2, oy = (bh - r.H) / 2;
                PushFaceClip(canvas, new RectF(r.X, r.Y, r.W, r.H));
                canvas.BlitRect(s, new RectF(r.X - ox, r.Y - oy, bw, bh), Rgba.White);
                canvas.PopClip();
                return;
            }
            var icon = art.CardPlaceholder(type);
            if (!icon.Valid) return;
            var scale = Math.Max(1, Math.Min(r.W / icon.W, r.H / icon.H));
            int iw = icon.W * scale, ih = icon.H * scale;
            canvas.BlitRect(icon, new RectF(r.CenterX - iw / 2, r.CenterY - ih / 2, iw, ih), Rgba.White);
        }

        /// <summary>Where seam <paramref name="k"/> (1 … n−1) of a fused window <paramref name="r"/> crosses height
        /// <paramref name="v"/> (0 top, 1 bottom): slanted like a cut ("/"), less so the more parts there are.</summary>
        public static float FusedSeamX(RectF r, int k, int n, float v)
        {
            var slant = r.W * 0.16f / Math.Max(1, n - 1);
            return r.X + r.W * k / n + slant * (0.5f - v);
        }

        /// <summary>A fused card's window: the still illustrations of its parts as slanted panes (up to four), each picture
        /// covering the whole window and moved towards its own pane so its subject shows there, cut by dark seams with a line
        /// of the fusion's pink light (docs/art-style.md: a white core, colour at the edges). The live crackle along the seams
        /// is drawn over the face (<see cref="DrawFusionSeams"/>).</summary>
        private static void DrawFusedIllustration(Canvas canvas, Art art, CardDefinition card, IRect r)
        {
            var parts = card.Parts; var n = Math.Min(4, parts.Count);
            var rf = new RectF(r.X, r.Y, r.W, r.H);
            var pane = new List<(float x, float y)>(4);
            var pictures = new (Sprite s, RectF dst)?[n];
            for (var k = 0; k < n; k++)
            {
                float xt0 = k == 0 ? r.X : FusedSeamX(rf, k, n, 0), xb0 = k == 0 ? r.X : FusedSeamX(rf, k, n, 1);
                float xt1 = k == n - 1 ? r.Right : FusedSeamX(rf, k + 1, n, 0), xb1 = k == n - 1 ? r.Right : FusedSeamX(rf, k + 1, n, 1);
                pane.Clear(); pane.Add((xt0, r.Y)); pane.Add((xt1, r.Y)); pane.Add((xb1, r.Bottom)); pane.Add((xb0, r.Bottom));
                var centre = r.X + r.W * (k + 0.5f) / n;
                var id = parts[k].Id;
                var anim = CardArtAnimations.For(art, id);
                if (anim != null || art.HasCardArt(id))
                {
                    var s = anim != null ? anim.Frame(anim.Still) : art.CardArt(id);
                    var scale = Math.Max(r.W / (double)s.W, r.H / (double)s.H);
                    int bw = Math.Max(r.W, MathX.Round(s.W * scale)), bh = Math.Max(r.H, MathX.Round(s.H * scale));
                    var cx = MathX.Round(r.CenterX + (centre - r.CenterX) * 0.75f);
                    var dst = new RectF(cx - bw / 2, r.Y - (bh - r.H) / 2, bw, bh);
                    canvas.BlitClippedConvex(s, dst, pane, Rgba.White, Blend.Alpha);
                    pictures[k] = (s, dst);
                }
                else
                {
                    var type = DesignType(parts[k]);
                    var (dark, light) = TypeBackdrop.TryGetValue(type, out var c) ? c : (new Rgba(30, 30, 40), new Rgba(70, 70, 90));
                    canvas.Polygon(pane, Glows.Scaled(light, 0.7));
                    var icon = art.CardPlaceholder(type);
                    if (icon.Valid) canvas.BlitClippedConvex(icon, new RectF(MathX.Round(centre) - icon.W, r.CenterY - icon.H, icon.W * 2, icon.H * 2), pane, Rgba.White, Blend.Alpha);
                }
            }
            // the cut melts: along each seam the two pictures interleave in an ordered (Bayer 4×4) dither, half and half at the
            // seam and thinning out over MeltBand, so they read as one picture joined by the fusion, not two cut-outs
            var cellPoly = new (float x, float y)[4];
            for (var k = 1; k < n; k++)
            {
                for (var y = r.Y; y < r.Bottom; y += MeltCell)
                {
                    var sx = FusedSeamX(rf, k, n, (y + MeltCell / 2f - r.Y) / r.H);
                    for (var x = (int)Math.Floor((sx - MeltBand) / MeltCell) * MeltCell; x < sx + MeltBand; x += MeltCell)
                    {
                        var d = x + MeltCell / 2f - sx; var w = 1 - Math.Abs(d) / MeltBand;
                        if (w <= 0 || x < r.X || x + MeltCell > r.Right) continue;
                        if ((MeltBayer[(y / MeltCell) & 3, (x / MeltCell) & 3] + 0.5f) / 16f >= w * 0.5f) continue;
                        var pic = d < 0 ? pictures[k] : pictures[k - 1];   // the other side's picture reaches across
                        if (!pic.HasValue) continue;
                        cellPoly[0] = (x, y); cellPoly[1] = (x + MeltCell, y); cellPoly[2] = (x + MeltCell, y + MeltCell); cellPoly[3] = (x, y + MeltCell);
                        canvas.BlitClippedConvex(pic.Value.s, pic.Value.dst, cellPoly, Rgba.White, Blend.Alpha);
                    }
                }
                float top = FusedSeamX(rf, k, n, 0), bottom = FusedSeamX(rf, k, n, 1);
                Seam(canvas, top, r.Y, bottom, r.Bottom, 12, new Rgba(54, 14, 38), Blend.Add);   // the fusion's light on both pictures
                Seam(canvas, top, r.Y, bottom, r.Bottom, 2, new Rgba(120, 40, 88), Blend.Add);
            }
            if (parts.Count > n)
            {
                var more = "+" + (parts.Count - n);
                var f = Fonts8(art);
                if (f != null) Txt.OutlinedCross(canvas, f, more, r.Right - f.Width(more) - 4, r.Y + 3, FusionSeamCore);
            }
        }

        private const int MeltCell = 2; private const float MeltBand = 10f;
        private static readonly int[,] MeltBayer = { { 0, 8, 2, 10 }, { 12, 4, 14, 6 }, { 3, 11, 1, 9 }, { 15, 7, 13, 5 } };

        /// <summary>A slanted band <paramref name="width"/> wide from (x0, y0) to (x1, y1).</summary>
        private static void Seam(Canvas canvas, float x0, float y0, float x1, float y1, float width, Rgba color, Blend blend)
        {
            var h = width / 2f;
            canvas.Polygon(new[] { (x0 - h, y0), (x0 + h, y0), (x1 + h, y1), (x1 - h, y1) }, color, 0, blend);
        }

        /// <summary>The live fusion on a fused card's window, over its face: along each seam the pink light crackles (a jagged
        /// line whose bends jump 12 times a second, a white core over a pink edge), motes run along it and now and then a
        /// four-point star flares on it. Deterministic (hash of the id, the seam and the step), at the card's scale, dimmed on
        /// unplayable cards; additive light multiplied by the canvas alpha (docs/art-style.md 4.1).</summary>
        private static void DrawFusionSeams(Canvas canvas, GameContext g, CardDefinition card, IRect rect, bool dim)
        {
            var parts = card.Parts; var n = Math.Min(4, parts.Count);
            if (n < 2) return;
            var zone = ZRect(ArtZone(g.Art, card.Rarity), rect.W, rect.H).Move(rect.X, rect.Y);
            var unit = Math.Max(1, MathX.Round(2.0 * rect.W / CardW)) / 2f * 2;   // 2 px at 1.0, whole pixels
            var r = new RectF(zone.X - unit, zone.Y - unit, zone.W + 2 * unit, zone.H + 2 * unit);   // the composed window (it runs under the frame)
            var light = (dim ? 0.35f : 1f) * canvas.Alpha;
            if (light <= 0.01f) return;
            var phase = PhaseOf(card.Id);
            var t = g.Time + phase;
            const int bends = 6;
            for (var k = 1; k < n; k++)
            {
                var step = (int)Math.Floor(t * 12);
                var glow = 0.75f + 0.25f * (float)Math.Sin(t * 3.1 + k);
                float px = 0, py = 0;
                for (var b = 0; b <= bends; b++)
                {
                    var v = b / (float)bends;
                    var jitter = b == 0 || b == bends ? 0f : (Hash01(card.Id, k * 31 + b, step) - 0.5f) * 3 * unit;
                    var x = FusedSeamX(r, k, n, v) + jitter; var y = zone.Y + 1 + (zone.H - 2) * v;
                    if (b > 0 && Hash01(card.Id, k * 53 + b, step) > 0.22f)   // a crackle, not a laser: some bends go dark each step
                    {
                        canvas.Line(px, py, x, y, Glows.Scaled(CardFusionLight, 0.42 * glow * light), Math.Max(2, unit), Blend.Add);
                        canvas.Line(px, py, x, y, Glows.Scaled(Rgba.White, 0.42 * glow * light), Math.Max(1, unit / 2), Blend.Add);
                    }
                    px = x; py = y;
                }
                for (var m = 0; m < 3; m++)   // motes running down the seam
                {
                    var u = (float)MathX.PyMod(t * 0.55 + m / 3.0 + k * 0.17, 1.0);
                    var env = (float)Math.Sin(Math.PI * u);
                    var x = FusedSeamX(r, k, n, u) + (float)Math.Sin(t * 5 + m * 2) * 2 * unit; var y = zone.Y + zone.H * u;
                    canvas.Fill(new RectF((float)Math.Floor(x / unit) * unit, (float)Math.Floor(y / unit) * unit, unit, unit), Glows.Scaled(FusionSeamCore, env * light), Blend.Add);
                }
                var cycle = (int)Math.Floor(t / 0.9 + k * 0.4); var w = (float)MathX.PyMod(t / 0.9 + k * 0.4, 1.0);   // a star flares on the seam
                if (w < 0.4f)
                {
                    var v = 0.15f + 0.7f * Hash01(card.Id, 97 + k, cycle);
                    var s = (float)Math.Sin(Math.PI * w / 0.4f);
                    var sx = FusedSeamX(r, k, n, v); var sy = zone.Y + zone.H * v;
                    var arm = Math.Max(1, (int)Math.Round(s * 2.5f * unit / 2));
                    for (var j = 1; j <= arm; j++)
                    {
                        var c = Glows.Scaled(CardFusionLight, s * light * (1 - 0.5 * (j - 1) / arm));
                        canvas.Fill(new RectF(sx + j * unit, sy, unit, unit), c, Blend.Add); canvas.Fill(new RectF(sx - j * unit, sy, unit, unit), c, Blend.Add);
                        canvas.Fill(new RectF(sx, sy + j * unit, unit, unit), c, Blend.Add); canvas.Fill(new RectF(sx, sy - j * unit, unit, unit), c, Blend.Add);
                    }
                    canvas.Fill(new RectF(sx, sy, unit, unit), Glows.Scaled(Rgba.White, s * light), Blend.Add);
                }
            }
        }

        private static readonly Rgba CardFusionLight = new Rgba(255, 138, 196);

        /// <summary>The card's own clock offset (FNV-1a of the id over 1000003 steps, like the animated art).</summary>
        private static float PhaseOf(string id)
        {
            unchecked { var h = 2166136261u; foreach (var ch in id) { h ^= ch; h *= 16777619u; } return (h % 1000003u) / 1000003f * 10f; }
        }

        private static float Hash01(string id, int slot, int step)
        {
            unchecked
            {
                var h = 2166136261u; foreach (var ch in id) { h ^= ch; h *= 16777619u; }
                h ^= (uint)slot * 0x9E3779B9u; h *= 16777619u; h ^= (uint)step * 0x85EBCA6Bu; h ^= h >> 13; h *= 0xC2B2AE35u; h ^= h >> 16;
                return (h & 0xFFFF) / 65535f;
            }
        }

        public static readonly Rgba FusionSeamEdge = new Rgba(200, 64, 138), FusionSeamCore = new Rgba(255, 196, 228);
        private static string DesignType(CardDefinition c) => CardDesign.TypeName(c.Kind);
        private static FontFace Fonts8(Art art) => art.Fonts?.Get(8);

        private static void DrawIcon(Canvas canvas, Art art, string name, int scale, int cx, int cy)
        {
            var s = art.Icon(name); if (!s.Valid) return;
            int w = s.W * scale, h = s.H * scale;
            canvas.BlitRect(s, new RectF(cx - w / 2, cy - h / 2, w, h), Rgba.White);
        }

        private static void DrawElementArt(Canvas canvas, Art art, string[] names, string type, IRect r)
        {
            var key = "elbg_" + string.Join("_", names) + "_" + r.W + "x" + r.H;
            var tex = art.Procedural(key, r.W, r.H, () => ElementBackdropPixels(names, r.W, r.H));
            canvas.BlitRect(new Sprite(tex), r, Rgba.White);
            var big = Math.Max(1, r.H / 22);
            int cx = r.CenterX, cy = r.Y + MathX.Round(r.H * 0.36);
            if (names.Length == 1) DrawIcon(canvas, art, ElementIcon[names[0]], big, cx, cy);
            else if (names.Length == 2)
            {
                DrawIcon(canvas, art, ElementIcon[names[0]], big, cx - r.W / 8, cy);
                DrawIcon(canvas, art, ElementIcon[names[1]], Math.Max(1, big - 1), cx + r.W / 4, cy - r.H / 8);
            }
            else
            {
                var small = Math.Max(1, big - 1); var step = r.W / (names.Length + 1);
                for (var k = 0; k < names.Length; k++) DrawIcon(canvas, art, ElementIcon[names[k]], small, r.X + step * (k + 1), cy + (k % 2 == 1 ? 6 : -6));
            }
            var kind = art.Icon(TypeIcon.TryGetValue(type, out var ti) ? ti : "ritual");
            if (kind.Valid) canvas.Blit(kind, r.X + 5, r.Y + 5);
        }

        /// <summary>_element_backdrop: banded gradient per element (diagonal split) + its motif (seeded like the original).</summary>
        private static Rgba[] ElementBackdropPixels(string[] names, int w, int h)
        {
            var px = new Rgba[w * h];
            var n = names.Length; const int bands = 6;
            void FillRect(int x, int y, int fw, int fh, Rgba c)
            {
                for (var yy = Math.Max(0, y); yy < Math.Min(h, y + fh); yy++)
                    for (var xx = Math.Max(0, x); xx < Math.Min(w, x + fw); xx++) px[yy * w + xx] = c;
            }
            for (var y = 0; y < h; y++)
            {
                var band = Math.Min(bands - 1, y * bands / Math.Max(1, h));
                var k = 1 - Math.Abs(band / (double)(bands - 1) - 0.5) * 1.4;
                for (var part = 0; part < n; part++)
                {
                    var (dark, mid, _) = ElementBackdrop[names[part]];
                    var col = new Rgba(MathX.Round(dark.R + (mid.R - dark.R) * k), MathX.Round(dark.G + (mid.G - dark.G) * k), MathX.Round(dark.B + (mid.B - dark.B) * k));
                    var x0 = Math.Max(0, MathX.Round((2.0 * part / n - y / (double)Math.Max(1, h)) * w));
                    var x1 = part < n - 1 ? Math.Min(w, MathX.Round((2.0 * (part + 1) / n - y / (double)Math.Max(1, h)) * w)) : w;
                    if (x1 > x0) FillRect(x0, y, x1 - x0, 1, col);
                }
            }
            for (var part = 0; part < n; part++)
            {
                var name = names[part];
                var rng = new PyRandom(17 + part);
                var motif = ElementBackdrop[name].motif;
                var count = Math.Max(8, w * h / 260 / n);
                for (var i = 0; i < count; i++)
                {
                    int x = rng.RandRange(w), y = rng.RandRange(h);
                    if ((int)((x / (double)w + y / (double)h) / 2 * n) != part && n > 1) continue;
                    if (name == "Fuego") FillRect(x, y, 2, 2, motif);
                    else if (name == "Agua") { for (var d = 0; d < 7; d++) FillRect(x + d, y + (d == 2 || d == 3 ? 1 : 0), 1, 1, motif); }
                    else if (name == "Tierra") FillRect(x, y, 3, 2, motif);
                    else FillRect(x, y, 9, 1, motif);
                }
            }
            return px;
        }

        private static void DrawElementChips(Canvas canvas, GameContext g, CardInfo info, IRect artRect)
        {
            if (info?.Chips == null || info.Chips.Length == 0) return;
            var scale = artRect.H >= 70 ? 2 : 1;
            var sizes = new List<(int w, int h)>();
            foreach (var chip in info.Chips) sizes.Add(ChipSize(g, chip, scale));
            var total = 0; foreach (var s in sizes) total += s.w; total += 3 * (sizes.Count - 1);
            var x = artRect.CenterX - total / 2;
            for (var i = 0; i < info.Chips.Length; i++)
            {
                DrawChip(canvas, g, info.Chips[i], scale, x, artRect.Bottom - sizes[i].h - 1, sizes[i]);
                x += sizes[i].w + 3;
            }
        }

        private static (int w, int h) ChipSize(GameContext g, (string element, int stacks, bool all) chip, int scale)
        {
            var icon = g.Art.Icon(ElementIcon[chip.element]);
            var iw = icon.Valid ? icon.W * scale : 0;
            var numFont = g.Fonts.Get(scale >= 2 ? 16 : 8);
            int nw = numFont.Width("+" + chip.stacks) + 2, nh = numFont.Height + 2;
            var ew = chip.all && scale >= 2 ? g.Fonts.Get(8).Width("todos") + 2 : 0;
            return (iw + nw + (ew > 0 ? ew + 2 : 0) + 8, Math.Max(iw, nh) + 4);
        }

        private static void DrawChip(Canvas canvas, GameContext g, (string element, int stacks, bool all) chip, int scale, int x, int y, (int w, int h) size)
        {
            var ink = g.Data.Glossary.ElementColor.TryGetValue(chip.element, out var c) ? c : Rgba.White;
            var rect = new RectF(x, y, size.w, size.h);
            canvas.Rect(rect, new Rgba(14, 10, 18, 235), 0, 6);
            canvas.Rect(rect, ink, 2, 6);
            var icon = g.Art.Icon(ElementIcon[chip.element]);
            var px = x + 3;
            if (icon.Valid)
            {
                int iw = icon.W * scale, ih = icon.H * scale;
                canvas.BlitRect(icon, new RectF(px, y + (size.h - ih) / 2, iw, ih), Rgba.White);
                px += iw + 1;
            }
            var numFont = g.Fonts.Get(scale >= 2 ? 16 : 8);
            var num = "+" + chip.stacks; var nh = numFont.Height + 2;
            Txt.OutlinedCross(canvas, numFont, num, px, y + (size.h - nh) / 2, ink);
            px += numFont.Width(num) + 2 + 2;
            if (chip.all && scale >= 2)
            {
                var f8 = g.Fonts.Get(8); var eh = f8.Height + 2;
                Txt.OutlinedCross(canvas, f8, "todos", px, y + (size.h - eh) / 2 + 1, ink);
            }
        }

        // ------------------------------------------------------------------ public drawing
        /// <summary>Ready keyword layers of a card for these flags (card_fx.ready_keywords).</summary>
        public static uint ReadyMask(CardDefinition card, uint flags) => CardTotals.Normalize(card, flags);

        /// <summary>draw_card: at (x, y), lifted 20 px when hovered or selected; returns its rect.</summary>
        public static RectF Draw(Canvas canvas, GameContext g, CardDefinition card, float x, float y, in CardShow show, bool selected = false, bool hovered = false)
        {
            var lift = selected || hovered ? -20 : 0;
            var rect = new IRect((int)x, (int)y + lift, CardW, CardH);
            var anim = CardArtAnimations.For(g.Art, card.Id);
            var body = anim != null ? HollowFace(g, card, show, CardW, CardH) : Face(g, card, show);
            var t = g.Time;
            var ready = ReadyMask(card, show.Ready);
            if (ready != 0) CardFx.DrawReadyBack(canvas, g.Art, card.Rarity, rect.CenterX, rect.CenterY, CardW, CardH, ready, t, 0);
            if (card.Chroma != ChromaKind.None) ChromaFx.DrawCardAura(canvas, g.Art, card.Rarity, rect.CenterX, rect.CenterY, CardW, CardH, 0, ChromaFx.Style(card.Chroma).Glow, t);
            if (anim != null) DrawAnimatedArt(canvas, g, card, anim, rect, show.Unaffordable);
            canvas.Blit(body, rect.X, rect.Y);
            if (card.IsFusion) DrawFusionSeams(canvas, g, card, rect, show.Unaffordable);
            if (card.Chroma != ChromaKind.None)
            {
                AnimateFace(canvas, body, rect, card.Chroma, t, 1f);
                ChromaFx.DrawMotes(canvas, g.Art, rect, card.Chroma, t);
            }
            if (ready != 0) CardFx.DrawReadyFront(canvas, g, rect.CenterX, rect.CenterY, CardW, CardH, ready, t, 0);
            if (selected || hovered)
                canvas.Rect(new IRect(rect.X - 2, rect.Y - 2, rect.W + 4, rect.H + 4), selected ? Colors.CardSelected : RarityColor(card.Rarity), 2, 10);
            return rect;
        }

        /// <summary>The animated illustration in the art window of a card drawn at <paramref name="rect"/>, before its hollow face.</summary>
        private static void DrawAnimatedArt(Canvas canvas, GameContext g, CardDefinition card, CardArtAnimation anim, IRect rect, bool dim)
        {
            var zone = ZRect(ArtZone(g.Art, card.Rarity), rect.W, rect.H).Move(rect.X, rect.Y);
            var margin = Math.Max(4, MathX.Round(4.0 * rect.W / CardW));       // what Compose adds under the frame
            anim.Draw(canvas, zone.Inflate(margin, margin), zone, g.Time, dim);
        }

        /// <summary>animate_card_face: sheen masked by the face and twinkles, over the blitted face.</summary>
        private static void AnimateFace(Canvas canvas, Sprite body, IRect rect, ChromaKind chroma, float t, float scale)
        {
            ChromaFx.Sheen(canvas, rect, chroma, t, body);
            ChromaFx.DrawTwinkles(canvas, rect, chroma, t, scale);
        }

        public const float ScaleStep = 0.05f;
        public static float QuantizeScale(float scale) => Math.Max(ScaleStep, MathX.Round(scale / ScaleStep) * ScaleStep);
        public static (int w, int h) CardSize(float scale) { var q = QuantizeScale(scale); return (MathX.Round(CardW * q), MathX.Round(CardH * q)); }

        /// <summary>draw_card_at: centred, scaled (5 % steps) and tilted. ``faceScale`` is the size the face is laid out at:
        /// the card then shows exactly the same text at any size (only resized), rendered at ×2 when shown bigger than its
        /// layout so the magnified text stays sharp. The combat hand lays every card out at 1.0, so hovering, aiming or
        /// playing a card never changes its fonts or line breaks.</summary>
        public static RectF DrawAt(Canvas canvas, GameContext g, CardDefinition card, float centerX, float centerY, in CardShow show,
            float scale = 1f, float angle = 0f, Rgba? outline = null, float? faceScale = null)
        {
            var (w, h) = CardSize(scale);
            var (fw, fh) = faceScale.HasValue ? CardSize(faceScale.Value) : (w, h);
            var res = ResFor(fw, w);
            var anim = CardArtAnimations.For(g.Art, card.Id);
            var body = anim != null ? HollowFace(g, card, show, fw, fh, res) : Face(g, card, show, fw, fh, res);
            var tilt = MathX.Round(angle);
            int cx = MathX.Round(centerX), cy = MathX.Round(centerY);
            var t = g.Time;
            var ready = ReadyMask(card, show.Ready);
            if (ready != 0) CardFx.DrawReadyBack(canvas, g.Art, card.Rarity, cx, cy, w, h, ready, t, tilt);
            var rect = new IRect(cx - w / 2, cy - h / 2, w, h);
            if (card.Chroma != ChromaKind.None) ChromaFx.DrawCardAura(canvas, g.Art, card.Rarity, cx, cy, w, h, tilt, ChromaFx.Style(card.Chroma).Glow, t);
            if (tilt != 0) canvas.PushRotateScale(cx, cy, tilt, 1f);
            if (anim != null) DrawAnimatedArt(canvas, g, card, anim, rect, show.Unaffordable);
            canvas.BlitRect(body, rect, Rgba.White);
            if (card.IsFusion) DrawFusionSeams(canvas, g, card, rect, show.Unaffordable);
            if (card.Chroma != ChromaKind.None) AnimateFace(canvas, body, rect, card.Chroma, t, Math.Max(0.5f, w / (float)CardW));
            if (tilt != 0) canvas.PopTransform();
            if (card.Chroma != ChromaKind.None) ChromaFx.DrawMotes(canvas, g.Art, rect, card.Chroma, t, 14, w / (float)CardW);
            if (outline.HasValue && tilt == 0) canvas.Rect(new IRect(rect.X - 3, rect.Y - 3, rect.W + 6, rect.H + 6), outline.Value, 3, 12);
            if (ready != 0) CardFx.DrawReadyFront(canvas, g, cx, cy, w, h, ready, t, tilt);
            return rect;
        }

        /// <summary>The face-down crystal back (card_back) at <paramref name="dst"/>.</summary>
        public static void DrawBack(Canvas canvas, Art art, RectF dst, Rgba? tint = null) => canvas.BlitRect(art.CardBack, dst, tint ?? Rgba.White);
    }
}
