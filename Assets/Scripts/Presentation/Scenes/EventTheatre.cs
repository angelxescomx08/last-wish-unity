using System;
using System.Collections.Generic;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>Where an event happens and who is there (Resources/Game/Data/events.json, written by Tools/GenerateEvents.py from the "scene" of each event of docs/events-catalog.json).</summary>
    public sealed class EventSceneInfo
    {
        /// <summary>The light on whoever is there. The place is the one of the floor, like in every other room.</summary>
        public Hour Hour;
        /// <summary>A sheet of <c>Enemies/</c>, or "npc:merchant" and the like (null: nobody).</summary>
        public string Actor;
        /// <summary>One of the things of Tools/SpriteEvents, or "foe:" and a sheet of <c>Enemies/</c> (null: nothing).</summary>
        public string Prop;

        public static Dictionary<string, EventSceneInfo> All(Art art)
        {
            var all = new Dictionary<string, EventSceneInfo>();
            foreach (var pair in Json.Obj(Json.Parse(art.ReadText("Data/events"))))
            {
                var o = Json.Obj(pair.Value);
                all[pair.Key] = new EventSceneInfo { Hour = Enum.TryParse<Hour>(Json.Str(o.Get("hour")) ?? "", true, out var hour) ? hour : default, Actor = Json.Str(o.Get("actor")), Prop = Json.Str(o.Get("prop")) };
            }
            return all;
        }
        private static readonly EventSceneInfo Nowhere = new EventSceneInfo { Prop = "coins" };
        public static EventSceneInfo Of(Art art, string id) => All(art).TryGetValue(id ?? "", out var info) ? info : Nowhere;
    }

    /// <summary>A thing of Tools/SpriteEvents: three rows of twelve cells, the loop as she finds it, the change (six cells) and the loop after her choice.</summary>
    public sealed class EventProp
    {
        public const int CellW = 128, CellH = 112, Ground = 104, Cells = 12, Change = 6, Scale = 2; public const float Fps = 8f, ChangeFps = 12f, HaloGain = 0.8f;
        private readonly Tex sheet, halo;
        public EventProp(Art art, string name) { sheet = art.Texture("Events/" + name); halo = art.Texture("Events/" + name + "_halo"); }
        public bool Valid => sheet != null;
        /// <summary>Its cell <paramref name="time"/> seconds after it appeared; <paramref name="since"/>: after her choice (negative: not yet).</summary>
        public static (int row, int column) At(float time, float since)
        {
            if (since < 0) return (0, (int)(time * Fps) % Cells); var k = (int)(since * ChangeFps);
            return k < Change ? (1, k) : (2, (int)((since - Change / ChangeFps) * Fps) % Cells);
        }
        public void Draw(Canvas canvas, float x, float ground, float time, float since)
        {
            if (sheet == null) return; var (row, column) = At(time, since); var dst = new RectF(x - CellW, ground - Ground * Scale, CellW * Scale, CellH * Scale);
            canvas.BlitRect(new Sprite(sheet, column * CellW, row * CellH, CellW, CellH), dst, Rgba.White); if (halo == null) return;
            var v = (int)(255 * HaloGain * MathX.Clamp01(canvas.Alpha)); canvas.BlitRect(new Sprite(halo, column * CellW / 2, row * CellH / 2, CellW / 2, CellH / 2), dst, new Rgba(v, v, v), Blend.Add);
        }
    }

    /// <summary>
    /// The upper half of an event: the place, she, whoever is there and the thing of the story, all alive (user, 2026-12-28: «que a los eventos les pongas animaciones bonitas […] tanto narrativas […] y sprites de animaciones»).
    /// She walks in, they speak to her in a bubble, and what her choice does is seen: the coins and the drops that she pays fly across, whoever is there answers, the thing opens, and what she wins rises in the light.
    /// It only shows what <see cref="EventSession"/> has already settled.
    /// </summary>
    public sealed class EventTheatre
    {
        public const float Height = 392f, GroundY = 336f, HeroX = 292f, ActorX = 900f, PropX = 640f, AloneX = 800f, PrizeX = 600f, PrizeY = 168f, Walk = 0.95f, PayT = 0.45f;
        private enum Fly { Coin, Heart, Clover, Drop, Spark }
        private sealed class Flyer { public Fly Kind; public float X0, Y0, X1, Y1, Arc, Delay, Life, Age; }
        private readonly Art art; private readonly FontRegistry fonts; private readonly IBackdrop place; private readonly HeroSheets hero; private readonly EnemySheet actor, second; private readonly NpcSheet npc; private readonly EventProp prop; private readonly BurstParticles fx; private readonly Rng rng;
        private readonly List<Flyer> flying = new List<Flyer>(); private float time, since = -1, heroT, actorT, shake, flash, prizeT = -1; private string heroAnim = "idle", actorAnim = "idle", line = ""; private float lineAge; private Rgba flashColor;
        private readonly List<(float at, Action act)> later = new List<(float, Action)>(); private readonly int seed; private bool failed;
        /// <summary>What rises in the middle: a relic, or the back of a card (null: neither).</summary>
        public RelicDefinition PrizeRelic { get; private set; } public bool PrizeCard { get; private set; }
        public EventSceneInfo Info { get; }
        public bool HasActor => actor != null || npc != null; public bool HasProp => prop != null || second != null;
        public bool Arrived => time >= Walk; public int Flying => flying.Count; public string HeroAnim => heroAnim; public string ActorAnim => actorAnim; public string Line => line;

        public EventTheatre(GameContext game, RunState run, EventDefinition definition)
        {
            art = game.Art; fonts = game.Fonts; Info = EventSceneInfo.Of(art, definition.Id); seed = (int)(PyRandom.Crc32(definition.Id) & 0x7fffffff); rng = new Rng(seed); fx = new BurstParticles(500, seed);
            place = Backdrops.ForRoom(art, run, seed);
            hero = art.Hero(Art.HeroIdFor(run.Hero.Name)); if (Info.Actor != null && Info.Actor.StartsWith("npc:", StringComparison.Ordinal)) npc = NpcSheet.Load(art, NpcMeta(Info.Actor.Substring(4))); else if (Info.Actor != null) actor = art.EnemySheetById(Info.Actor);
            if (Info.Prop != null) { if (Info.Prop.StartsWith("foe:", StringComparison.Ordinal)) second = art.EnemySheetById(Info.Prop.Substring(4)); else prop = new EventProp(art, Info.Prop); }
        }
        public static string NpcMeta(string name) => name == "merchant" || name == "pack_seller" ? "Shop/" + name : name == "alchemist" ? "Alchemist/alchemist" : "Warlock/warlock";
        public void Release() => Backdrops.Close(place);

        // ------------------------------------------------------------------ where everybody is
        private float ThingX => HasActor ? PropX : AloneX; private float WhoX => HasProp ? ActorX : AloneX + 40;
        private float HeroNow { get { var k = MathX.Clamp01(time / Walk); return HeroX - 360 * (1 - k) * (1 - k * .35f); } }
        /// <summary>Who answers her: whoever is there or, if nobody is, the thing.</summary>
        private (float x, float y) Other => HasActor ? (WhoX - 20, GroundY - 96) : (ThingX, GroundY - 70);
        private float HeadTop
        {
            get
            {
                if (actor != null) return GroundY - actor.Anchor.y + actor.Top; if (npc != null) return npc.Rect(WhoX, GroundY).Y + npc.Top * npc.Scale;
                return second != null ? GroundY - second.Anchor.y + second.Top : GroundY - 172;
            }
        }

        // ------------------------------------------------------------------ what happens
        /// <summary>Whoever is there (or the thing) says <paramref name="text"/>.</summary>
        public void Say(string text) { line = text ?? ""; lineAge = Arrived ? 0 : time - Walk - 0.25f; }
        private void HeroPlays(string anim) { heroAnim = anim; heroT = 0; }
        private void ActorPlays(string anim) { if (actor != null && actor.Animations.ContainsKey(anim) || npc != null && npc.Clips.ContainsKey(anim)) { actorAnim = anim; actorT = 0; } }
        private void At(float delay, Action act) => later.Add((time + delay, act));
        private void Send(Fly kind, int n, float x0, float y0, float x1, float y1, float arc, float delay = 0, float life = 0.62f)
        {
            for (var i = 0; i < n; i++) flying.Add(new Flyer { Kind = kind, X0 = x0 + (float)rng.Uniform(-18, 18), Y0 = y0 + (float)rng.Uniform(-14, 14), X1 = x1 + (float)rng.Uniform(-16, 16), Y1 = y1 + (float)rng.Uniform(-18, 18), Arc = arc * (float)rng.Uniform(.7, 1.25), Delay = delay + i * 0.045f, Life = life });
        }
        /// <summary>Her choice has been settled: what she pays goes, and then what comes of it.</summary>
        public void Play(EventChoice choice, EventEffect effect, bool success, bool over, RelicDefinition given = null)
        {
            if (choice == null || effect == null) return; if (!Arrived) time = Walk; line = ""; failed = !success; if (choice.IsExit) return;
            float hx = HeroX, hy = GroundY - 80; var (ox, oy) = Other; var wait = 0.05f;
            if (choice.GoldCost > 0) { Send(Fly.Coin, Math.Min(12, 3 + choice.GoldCost / 8), hx, hy, ox, oy, 90); wait = PayT; }
            if (choice.HpCost > 0 || choice.MaxHpCost > 0) { HeroPlays("hurt"); Send(choice.MaxHpCost > 0 ? Fly.Heart : Fly.Drop, 9, hx, hy, ox, oy, 60, 0.08f); wait = PayT + 0.1f; }
            At(wait, () =>
            {
                if (over || success) since = Math.Max(since, 0);
                if (!success) { ActorPlays("attack"); At(HasActor ? 0.3f : 0.1f, () => { shake = 1; Flash(new Rgba(200, 30, 40), .5f); if (effect.Damage > 0) { HeroPlays("hurt"); fx.Burst(hx, hy, 26, new[] { new Rgba(255, 90, 80), new Rgba(160, 20, 34), Rgba.White }, (90f, 300f), null, (.3f, .7f), (2f, 4f), ParticleStyle.Square, 2f, 260f); } }); return; }
                ActorPlays("cast"); if (choice.GoldCost == 0 && choice.HpCost == 0 && choice.MaxHpCost == 0) HeroPlays("cast"); Flash(new Rgba(255, 230, 170), .28f);
                fx.Burst(ox, oy, 30, new[] { Rgba.White, new Rgba(255, 220, 130), new Rgba(190, 140, 255) }, (60f, 260f), null, (.4f, .9f), (2f, 3.5f), ParticleStyle.Spark, 2.4f);
                if (effect.Gold > 0) Send(Fly.Coin, Math.Min(26, 6 + effect.Gold / 10), ox, oy, hx, hy, 130, 0.25f, .75f);
                if (effect.Heal > 0) Send(Fly.Spark, Math.Min(18, 6 + effect.Heal / 3), hx, GroundY - 8, hx, GroundY - 150, 0, 0.3f, .9f);
                if (effect.MaxHp > 0) Send(Fly.Heart, Math.Min(9, 3 + effect.MaxHp / 2), ox, oy, hx, hy, 110, 0.35f, .8f);
                if (effect.Luck > 0) Send(Fly.Clover, Math.Min(9, 2 + effect.Luck), ox, oy, hx, hy, 150, 0.4f, .85f);
                if (effect.Wounds > 0) Send(Fly.Drop, 6, ox, oy, hx, hy, 70, 0.5f);
                if (effect.Strength + effect.Dexterity > 0) Send(Fly.Spark, 14, ox, oy, hx, hy, 120, 0.4f, .8f); if (effect.UpgradeAll) Send(Fly.Spark, 22, ox, oy, hx, hy, 160, 0.35f, .9f);
                if (effect.Relic.Length > 0 || effect.Gift > 0 && given != null) { PrizeRelic = given ?? RunContent.RelicByTag(effect.Relic) ?? RunContent.RelicById(effect.Relic); prizeT = -0.35f; }
                else if (effect.Card > 0 || effect.ChoosesCard) { PrizeCard = true; prizeT = -0.35f; }
            });
        }
        private void Flash(Rgba c, float a) { flash = a; flashColor = c; }
        /// <summary>The next stage of the same event: what has risen goes.</summary>
        public void Next(string say) { PrizeRelic = null; PrizeCard = false; prizeT = -1; Say(say); }

        public void Update(float dt)
        {
            time += dt; heroT += dt; actorT += dt; lineAge += dt; if (since >= 0) since += dt; shake = Math.Max(0, shake - dt * 3.2f); flash = Math.Max(0, flash - dt * 1.3f); place.Update(dt); fx.Update(dt);
            for (var i = 0; i < later.Count; i++) if (later[i].at <= time) { var act = later[i].act; later.RemoveAt(i--); act(); }
            if (heroAnim != "idle" && heroT >= hero.Seconds(heroAnim)) { heroAnim = "idle"; heroT = 0; } if (actorAnim != "idle" && actorT >= ActorSeconds(actorAnim)) { actorAnim = "idle"; actorT = 0; }
            if (PrizeRelic != null || PrizeCard) { var before = prizeT; prizeT += dt; if (before < 0 && prizeT >= 0) { fx.Burst(PrizeX, PrizeY, 40, new[] { Rgba.White, PrizeColor, Glows.Scaled(PrizeColor, .7) }, (80f, 300f), null, (.5f, 1.1f), (2f, 4f), ParticleStyle.Spark, 2f); } }
            for (var i = flying.Count - 1; i >= 0; i--)
            {
                var f = flying[i]; f.Delay -= dt; if (f.Delay > 0) continue; f.Age += dt; if (f.Age < f.Life) continue; flying.RemoveAt(i);
                if (f.Kind == Fly.Coin) fx.Burst(f.X1, f.Y1, 3, new[] { new Rgba(255, 240, 170), new Rgba(240, 180, 60) }, (30f, 110f), null, (.2f, .4f), (1.5f, 2.5f), ParticleStyle.Spark, 3f);
            }
            if (time < Walk && (int)(time * 9) != (int)((time - dt) * 9)) fx.Burst(HeroNow, GroundY + 2, 3, new[] { new Rgba(120, 110, 130), new Rgba(80, 74, 96) }, (12f, 46f), ((float)Math.PI * 1.1f, (float)Math.PI * 1.9f), (.25f, .45f), (2f, 3f), ParticleStyle.Square, 3f);
        }
        private float ActorSeconds(string anim) => actor != null ? actor.Seconds(anim) : npc != null && npc.Clips.TryGetValue(anim, out var c) ? c.Total : 0;
        private Rgba PrizeColor => PrizeRelic != null ? CardWidget.RarityColor(PrizeRelic.Rarity) : new Rgba(190, 140, 255);

        // ------------------------------------------------------------------ drawing
        public void Draw(Canvas canvas)
        {
            var sx = shake > 0 ? (float)Math.Round(Math.Sin(shake * 46) * 4 * shake) * 2 : 0; canvas.PushTranslate(sx, 0); place.Draw(canvas); var warm = LightOf(Info.Hour);
            Glows.Draw(canvas, art, WhoOrThingX, GroundY - 40, 250, Glows.Scaled(warm, .34 + .04 * Math.Sin(time * 1.7))); Glows.Draw(canvas, art, HeroNow, GroundY - 50, 170, Glows.Scaled(warm, .2));
            canvas.PushAlpha(MathX.Clamp01(time / .5f)); if (prop != null) { GroundShadow.Draw(canvas, art, ThingX, GroundY, 170, 2, .8f, GroundShadow.FloorLight); prop.Draw(canvas, ThingX, GroundY, time, since); } if (second != null) Creature(canvas, second, "idle", time, ThingX); DrawActor(canvas); canvas.PopAlpha();
            DrawHero(canvas); DrawFlyers(canvas); DrawPrize(canvas); fx.Draw(canvas, art); canvas.PopTransform();
            if (flash > 0) canvas.Fill(new RectF(0, 0, Canvas.Width, Height), flashColor.WithAlpha((int)(255 * Math.Min(1, flash))), Blend.Alpha);
            if (time < .45f) canvas.Fill(new RectF(0, 0, Canvas.Width, Canvas.Height), new Rgba(4, 2, 8, (int)(255 * (1 - time / .45f))));
        }
        private float WhoOrThingX => HasActor ? HasProp ? (PropX + ActorX) / 2 : WhoX : ThingX;
        private static Rgba LightOf(Hour hour) => hour switch { Hour.Moonlit => new Rgba(120, 170, 255), Hour.Blood => new Rgba(255, 90, 80), Hour.Golden => new Rgba(255, 206, 110), Hour.Jade => new Rgba(110, 230, 150), Hour.Violet => new Rgba(180, 120, 255), Hour.Ashen => new Rgba(190, 180, 180), Hour.Dusk => new Rgba(255, 150, 110), _ => new Rgba(230, 210, 180) };

        private void DrawHero(Canvas canvas)
        {
            var walking = time < Walk; var bob = walking ? -2 * (float)Math.Floor(2.2 * Math.Abs(Math.Sin(time * 14))) : 0; var frame = hero.Frame(heroAnim, heroT, 192, out var scale); float w = frame.W * scale, h = frame.H * scale;
            var r = new RectF((float)Math.Floor((HeroNow - w / 2) / 2) * 2, GroundY - HeroSheetFloor(h) + bob, w, h); hero.DrawShadow(canvas, art, heroAnim, heroT, new RectF(r.X, r.Y - bob, w, h)); canvas.Blit(frame, r.X, r.Y, scale); hero.DrawHalo(canvas, heroAnim, heroT, r);
        }
        private static float HeroSheetFloor(float h) => (float)Math.Floor(h * 94 / HeroSheets.NativeCell);
        private void DrawActor(Canvas canvas)
        {
            if (actor != null) Creature(canvas, actor, actorAnim, actorAnim == "idle" ? time : actorT, WhoX); if (npc == null) return;
            var r = npc.Rect(WhoX, GroundY); r = new RectF(2 * WhoX - r.Right, r.Y, r.W, r.H); GroundShadow.Draw(canvas, art, WhoX, GroundY, (npc.Feet.w + 26) * npc.Scale, npc.Scale, 1f, GroundShadow.FloorLight); npc.Draw(canvas, line.Length > 0 && lineAge > 0 && lineAge * 40 < line.Length && npc.Clips.ContainsKey("talk") ? "talk" : actorAnim, actorAnim == "idle" ? time : actorT, r, 1f, true);
        }
        private void Creature(Canvas canvas, EnemySheet sheet, string anim, float t, float x)
        {
            var (ax, ay) = sheet.Anchor; var dst = new RectF((float)Math.Floor((x - ax) / 2) * 2, GroundY - ay, sheet.Size.w, sheet.Size.h); GroundShadow.Draw(canvas, art, x, GroundY, Math.Min(420, sheet.IdleBox.w * sheet.Scale * .8f), 2, .9f, GroundShadow.FloorLight); canvas.BlitRect(sheet.Frame(anim, t), dst, Rgba.White);
            if (!sheet.HasHalo) return; var v = (int)(255 * sheet.HaloGain * MathX.Clamp01(canvas.Alpha)); canvas.BlitRect(sheet.Halo(anim, t), dst, new Rgba(v, v, v), Blend.Add);
        }
        private void DrawFlyers(Canvas canvas)
        {
            foreach (var f in flying)
            {
                if (f.Delay > 0) continue; var k = f.Age / f.Life; var e = k * k * (3 - 2 * k); float x = f.X0 + (f.X1 - f.X0) * e, y = f.Y0 + (f.Y1 - f.Y0) * e - f.Arc * 4 * k * (1 - k); x = (float)Math.Floor(x / 2) * 2; y = (float)Math.Floor(y / 2) * 2;
                if (f.Kind == Fly.Drop) { canvas.Fill(new RectF(x - 4, y - 4, 8, 8), new Rgba(90, 8, 20)); canvas.Fill(new RectF(x - 2, y - 6, 4, 10), new Rgba(220, 40, 50)); canvas.Fill(new RectF(x - 2, y - 4, 2, 2), new Rgba(255, 170, 160)); continue; }
                if (f.Kind == Fly.Spark) { var a = 1 - k; canvas.PushAlpha(a); canvas.Fill(new RectF(x - 2, y - 8, 4, 16), new Rgba(130, 240, 130)); canvas.Fill(new RectF(x - 8, y - 2, 16, 4), new Rgba(130, 240, 130)); canvas.Fill(new RectF(x - 2, y - 2, 4, 4), Rgba.White); canvas.PopAlpha(); continue; }
                var icon = art.Icon(f.Kind == Fly.Coin ? "coin" : f.Kind == Fly.Heart ? "heal" : "clover"); if (!icon.Valid) continue; var wide = f.Kind == Fly.Coin ? Math.Max(.25f, Math.Abs((float)Math.Cos(f.Age * 13 + f.Arc))) : 1f; float w = (float)Math.Round(icon.W * wide) * 2, h = icon.H * 2; canvas.BlitRect(icon, new RectF(x - w / 2, y - h / 2, w, h), Rgba.White);
            }
        }
        private Sprite Rays() => new Sprite(art.Procedural("event_rays", 128, 128, () =>
        {
            var px = new Rgba[128 * 128]; for (var y = 0; y < 128; y++) for (var x = 0; x < 128; x++) { double dx = x - 63.5, dy = y - 63.5, d = Math.Sqrt(dx * dx + dy * dy) / 63.5; var a = Math.Max(0, Math.Cos(Math.Atan2(dy, dx) * 10) - .1) * Math.Max(0, 1 - d); var v = (int)(210 * a); px[y * 128 + x] = new Rgba(v, v, v); }
            return px;
        }, smooth: true));
        private void DrawPrize(Canvas canvas)
        {
            if (prizeT < 0 || PrizeRelic == null && !PrizeCard) return; var k = MathX.Clamp01(prizeT / .5f); var pop = k < 1 ? 1 - (1 - k) * (1 - k) * (1 + 2.2f * -k) : 1; var c = PrizeColor; var y = PrizeY + 90 * (1 - k) * (1 - k) + (float)Math.Round(Math.Sin(time * 2.1) * 3) * 2;
            Glows.Draw(canvas, art, PrizeX, y, 150, Glows.Scaled(c, .55 * k)); canvas.BlitRotated(Rays(), PrizeX, y, time * 22, 2.6f * k, Glows.Scaled(c, .9), Blend.Add); canvas.BlitRotated(Rays(), PrizeX, y, -time * 15, 1.8f * k, Glows.Scaled(Rgba.White, .4), Blend.Add);
            if (PrizeRelic != null) { var icon = art.Relic(PrizeRelic.Name); if (icon.Valid) canvas.BlitCentered(icon, PrizeX, y, Math.Max(.2f, 3 * pop)); return; }
            var back = art.CardBack; if (!back.Valid) return; float h = 150 * pop, w = h * back.W / back.H * Math.Max(.12f, (float)Math.Abs(Math.Cos(Math.Min(prizeT, 1.6f) / 1.6f * Math.PI * 2))); canvas.BlitRect(back, new RectF(PrizeX - w / 2, y - h / 2, w, h), Rgba.White);
        }

        /// <summary>What they say, in a paper bubble over their head (or beside it when there is no room above). Drawn over the panels.</summary>
        public SpeechBubble.View Bubble()
        {
            if (line.Length == 0 || lineAge < 0) return null; var font = fonts.Get(13); var x = HasActor ? WhoX : ThingX; var top = HeadTop; var view = SpeechBubble.Layout(font, line, 300, (x - 14, top + 20), top, 560, Canvas.Width - 20);
            if (view.Box.Y >= 100) return view; var half = (actor != null ? actor.Anchor.x - actor.IdleBox.x * actor.Scale : 90); var w = view.Box.W; view = SpeechBubble.Layout(font, line, 300, (Math.Max(440, x - half - w / 2 + 30), 0), 100 + view.Box.H + 16, 380, Math.Max(400 + w, x - Math.Min(half, 200) + 60)); return view;
        }
        public void DrawBubble(Canvas canvas) { var view = Bubble(); if (view != null) SpeechBubble.Draw(canvas, fonts.Get(13), view, (int)(lineAge * 42), lineAge, 1f); }
        /// <summary>Everything that was going to be said is already on the screen.</summary>
        public void Hurry() { if (!Arrived) time = Walk; if (lineAge * 42 < line.Length) lineAge = line.Length / 42f + 1; }
        public bool Failed => failed;
    }
}
