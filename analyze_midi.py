from music21 import converter, harmony, stream

score = converter.parse("output/teste.mid")

print("\n=== TONALIDADE ===")
print(score.analyze('key'))

print("\n=== PROGRESSÃO PRINCIPAL ===")

# transforma em acordes
chordified = score.chordify()

seen = []

for measure in chordified.getElementsByClass(stream.Measure):

    notes = measure.notes

    if len(notes) == 0:
        continue

    try:
        chord_symbol = harmony.chordSymbolFigureFromChord(notes[0])

        if chord_symbol not in seen:
            print(chord_symbol)
            seen.append(chord_symbol)

    except:
        pass