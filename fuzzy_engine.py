import numpy as np
 FuzzyEngine:

    def fever_membership(self, value):
        if value < 37:
            return "Low"
        elif 37 <= value <= 38:
            return "Medium"
        else:
            return "High"

    def cough_membership(self, value):
        if value <= 2:
            return "Mild"
        elif value <= 5:
            return "Moderate"
        else:
            return "Severe"
class