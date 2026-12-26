using System;
using System.Linq;
using LastWish.Domain;

namespace LastWish.Presentation
{
    /// <summary>
    /// The words of the cards, explained with the card in her hand the first time each one comes out (user, 2026-12-25: «no entendieron […] el tema de las habilidades»):
    /// "Combo · si ya jugaste otra carta este turno, Finta también: +4 de escudo". A note stands on the floor between the fighters, one at a time and two at most in a
    /// fight. It never stops anything: it goes when it is touched, when the turn ends or by itself.
    /// </summary>
    public sealed partial class CombatScene
    {
        private const int NoteX = 372, NoteY = 334, NoteW = 316, NotesPerFight = 2;
        private const float NoteStays = 16f, NoteAfter = 1.2f;
        private sealed class Note { public string What, Icon, Title, Text; public float Age; }
        private Note note; private int notesShown; private float noteWait; private RectF noteRect;
        /// <summary>The note on the floor now ("Combo: …"), or null.</summary>
        public string NoteText => note == null ? null : note.Title + ": " + note.Text;
        public RectF NoteRect => noteRect;

        private void UpdateNotes(float dt)
        {
            if (!Game.Prefs.Teach) { note = null; return; }
            if (note != null) { note.Age += dt; if (note.Age > NoteStays || !HandFree) note = null; return; }
            noteWait = HandFree && overlay == null && banners.Active.Count == 0 ? noteWait + dt : 0f;   // not while a rule or a list is being read
            if (noteWait < NoteAfter || notesShown >= NotesPerFight) return;
            noteWait = 0f; note = NextNote(); if (note == null) return;
            Guide.FirstTime(Game, note.What); notesShown++;
        }

        /// <summary>The first word of the hand she has not been told about.</summary>
        private Note NextNote()
        {
            bool New(string what) => !Game.Prefs.Seen.ContainsKey(what);
            foreach (var card in state.Hand)
            {
                var info = Info(card);
                foreach (var (key, icon, name, asks) in Guide.Keywords)
                    if (info.KeywordText.TryGetValue(key, out var also) && !string.IsNullOrEmpty(also) && New("palabra:" + key))
                        return new Note { What = "palabra:" + key, Icon = icon, Title = name, Text = "Si " + asks.TrimEnd('.') + ", " + card.Name + " hace también esto: " + also.TrimEnd('.') + "." };
                if (info.Exhaust && New("palabra:exhaust")) return new Note { What = "palabra:exhaust", Icon = "exhaust", Title = "Agotar", Text = card.Name + " solo se puede jugar una vez por combate. En el siguiente la vuelves a tener." };
                if (info.Ethereal && New("palabra:ethereal")) return new Note { What = "palabra:ethereal", Icon = "ethereal", Title = "Etérea", Text = "Si no juegas " + card.Name + " este turno, desaparece hasta el siguiente combate." };
                if (card.Kind == CardKind.Power && New("palabra:power")) return new Note { What = "palabra:power", Icon = "ritual", Title = "Poder", Text = card.Name + " se queda encendido todo el combate. Cuanto antes lo juegues, más lo aprovechas." };
            }
            return null;
        }

        /// <summary>A click or a tap on the note takes it away, and does nothing else.</summary>
        private bool TouchNote(float x, float y) { if (note == null || !noteRect.Contains(x, y)) return false; note = null; Sound.PlayCancel(); return true; }

        private void DrawNote(Canvas canvas)
        {
            if (note == null || overlay != null) return;
            var g = Game.Data.Glossary; var font = Fonts.Get(14); var lines = RichText.Lines(g, note.Text, font, NoteW - 58, new Rgba(236, 228, 212), true); var a = Math.Min(1f, Math.Min(note.Age / 0.2f, (NoteStays - note.Age) / 0.4f));
            var h = 40 + lines.Length * font.LineSize; noteRect = new RectF(NoteX, NoteY, NoteW, h); if (a <= 0) return;
            canvas.PushAlpha(a); var gold = Colors.TextAccent; PixelUi.PixelBox(canvas, noteRect, new Rgba(20, 14, 30, 236), gold, new Rgba(44, 34, 56, 236));
            var icon = Art.Icon(note.Icon); canvas.Blit(icon, NoteX + 24 - icon.W, NoteY + h / 2f - icon.H, 2);
            PixelUi.InkText(canvas, Art, note.Title, 16, Anchor.TopLeft, NoteX + 48, NoteY + 8, gold, true, true); PixelUi.InkText(canvas, Art, "×", 16, Anchor.TopRight, noteRect.Right - 10, NoteY + 6, new Rgba(186, 176, 170), true);
            for (var k = 0; k < lines.Length; k++) lines[k].Draw(canvas, NoteX + 48, NoteY + 32 + k * font.LineSize);
            canvas.PopAlpha();
        }
    }
}
