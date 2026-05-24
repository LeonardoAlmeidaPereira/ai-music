from basic_pitch.inference import predict
from basic_pitch import ICASSP_2022_MODEL_PATH


model_output, midi_data, note_events = predict(
    "input/teste.wav",
    model_or_model_path=ICASSP_2022_MODEL_PATH
)

midi_data.write("output/teste.mid")

print("MIDI gerado com sucesso!")
