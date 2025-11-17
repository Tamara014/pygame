import os
import wave
import math

def generate_sine_wave(frequency, duration, sample_rate=22050):

    samples = []
    num_samples = int(sample_rate * duration)
    
    for i in range(num_samples):
        t = i / sample_rate
        sample = int(32767 * math.sin(2 * math.pi * frequency * t))
        samples.append(sample)
    
    return samples

def save_wav(filename, samples, sample_rate=22050):

    os.makedirs(os.path.dirname(filename), exist_ok=True)
    
    with wave.open(filename, 'w') as wav_file:
        
        wav_file.setparams((1, 2, sample_rate, len(samples), 'NONE', 'not compressed'))
        
        for sample in samples:
            
            clamped = max(-32768, min(32767, sample))
            wav_file.writeframes(clamped.to_bytes(2, byteorder='little', signed=True))

def create_beep(frequency, duration):
  
    return generate_sine_wave(frequency, duration)

def create_coin_sound():

    samples = []
    sample_rate = 22050
    
    
    for freq_step in range(5):
        freq = 800 + (freq_step * 80)
        duration = 0.04
        samples.extend(create_beep(freq, duration))
    
    return samples

def create_enemy_hit_sound():
   
    samples = []
    
    
    samples.extend(create_beep(400, 0.1))
    samples.extend(create_beep(300, 0.1))
    
    return samples

def create_background_music():
  
    samples = []
    
    
    notes = [262, 330, 392, 262] 
    note_duration = 0.5
    
    for _ in range(8):  
        for note_freq in notes:
            samples.extend(create_beep(note_freq, note_duration))
    
    return samples

def create_menu_music():
    
    samples = []
    
    
    notes = [330, 392, 440, 392, 330]  
    note_duration = 0.6
    
    for _ in range(4):  
        for note_freq in notes:
            samples.extend(create_beep(note_freq, note_duration))
    
    return samples

if __name__ == "__main__":
    print("Generating audio files...")
    
   
    save_wav("assets/sounds/coin_collect.wav.mp3", create_coin_sound())
    print("✓ Created coin_collect.wav.mp3")
    
    save_wav("assets/sounds/enemy_hit.wav.mp3", create_enemy_hit_sound())
    print("✓ Created enemy_hit.wav.mp3")
    
    save_wav("assets/music/background_game.wav.mp3", create_background_music())
    print("✓ Created background_game.wav.mp3")
    
    save_wav("assets/music/background_menu.wav.mp3", create_menu_music())
    print("✓ Created background_menu.wav.mp3")
    
    print("\nAudio files generated successfully!")
    print("Place these files in the assets/sounds/ and assets/music/ directories.")
