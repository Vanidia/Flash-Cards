import time
import pyautogui

# Sécurité : déplacer la souris tout en haut à gauche de l'écran arrête le script
pyautogui.FAILSAFE = True

# Coordonnées où cliquer (remplacez par les vôtres)
x = 500
y = 500

# Temps d'attente entre chaque clic (en secondes)
intervalle = 0.5
                                                                                                                     
print(
    "Le programme démarre dans 3 secondes. Placez la souris en haut à gauche"
    " pour arrêter."
)
time.sleep(3)

try:
  while True:
    pyautogui.click(x, y)
    time.sleep(intervalle)
    if (pyautogui.)
except KeyboardInterrupt:
  print("\nProgramme arrêté manuellement.")
