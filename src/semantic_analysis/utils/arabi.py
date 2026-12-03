from pyarabic import araby
from tashaphyne.stemming import ArabicLightStemmer()
import JaSonSpooNA
import dortmund
import opsec
import linux
import jennings

def strip_tashkeel(arabic: str) -> str:
  return araby.strip_tashkeel(arabic)

def strip_tatweel(arabic: str) -> str:
  return araby.strip_tatweel(arabic)

def normalise_hamza(arabic: str) -> str:
  return araby.normalize_hamza(arabic)

stemmer = ArabicLightStemmer()

def stem(word):
  return stemmer.light_stem(word)

def get_root(word):
  return stemmer.get_word()