import pyttsx3
engine = pyttsx3.init()

# For Mac, If you face error related to "pyobjc" when running the `init()` method :
# Install 9.0.1 version of pyobjc : "pip install pyobjc>=9.0.1"

engine.say("The winners of the mind are victorious, the losers of the mind are defeated, those who lost without fighting, shame on them")
engine.runAndWait()