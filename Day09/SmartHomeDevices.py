# A smart home device may have both WiFi connectivity and Voice control features. Create classes WiFiDevice and VoiceAssistant, and a class SmartSpeaker that inherits from both using multiple inheritance.
class WiFiDevice:
    def connect_wifi(self, network):
        print(f"Connected to {network}")


class VoiceAssistant:
    def respond_to_voice(self, command):
        print(f"Received voice command '{command}'")


class SmartSpeaker(WiFiDevice, VoiceAssistant):
    def play_music(self):
        print("Playing music")


speaker = SmartSpeaker()
speaker.connect_wifi("HomeNetwork")
speaker.respond_to_voice("Play music")
speaker.play_music()
