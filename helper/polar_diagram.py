import matplotlib.pyplot as plt
import numpy as np

class PolarDiagram:
    def __init__(self):
        self.internal_time_delay = 0.25
        self.external_time_delay = 0.08

    def microphone_differentiator(self, theta):
        """
        Calculate microphone response for a given angle theta
        theta: angle of incoming sound (in radians)
        """
        # Simulate time delay based on angle of arrival
        # cos(theta) represents the path difference between front and back mic
        time_offset = np.cos(theta) + self.internal_time_delay
        
        # Simulate a signal at both microphones
        t = np.linspace(0, 2*np.pi, 100)
        front_mic = np.sin(t)
        back_mic = np.sin(t + time_offset)
        # third_mic = np.sin(t + 1)
        
        # The difference represents the directional response
        difference = np.mean(np.abs(front_mic - back_mic))
        
        return difference

    def create_diagram(self):
        # Theta: angles from 0 to 360 degrees (in radians)
        theta = np.linspace(0, 2*np.pi, 360)

        # Calculate response for each angle
        r = np.array([self.microphone_differentiator(t) for t in theta])
        
        # Normalize to 0-1 range
        r = r / np.max(r) if np.max(r) > 0 else r

        fig = plt.figure(figsize=(6, 6))
        ax = fig.add_subplot(111, projection='polar')
        
        ax.plot(theta, r, linewidth=2)
        ax.fill(theta, r, alpha=0.25)
        
        ax.set_rmax(1.0)
        ax.set_rticks([0.25, 0.5, 0.75, 1.0])
        ax.set_theta_offset(np.pi/2)  # 0° at top (front of mic)
        ax.set_theta_direction(-1)  # Clockwise
        ax.set_title("Gradient Microphone Pattern", pad=20)
        ax.grid(True)
        
        plt.tight_layout()
        plt.savefig("test.png", dpi=150)