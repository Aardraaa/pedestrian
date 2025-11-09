import pyttsx3
import config

class VoiceFeedback:
  def __init__(self):
      self.engine = pyttsx3.init()
      self.engine.setProperty('rate', config.VOICE_RATE)

  def speak(self, text):
       self.engine.say(text)
       self.engine.runAndWait()
