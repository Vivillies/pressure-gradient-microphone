import matplotlib.pyplot as plt
import numpy as np
import math

class PolarDiagram:
    def __init__(self, ti):
        self.internal_time_delay = ti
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
    
    def create_signal(self, frequency: int, time_delay: int = 1) -> tuple[list[int], list[int]]:
        mic_signal = np.arange(0.0, frequency, 0.01)
        mic_signal_time =  np.cos(2 * time_delay * np.pi * mic_signal)

        # difference = front_mic_time - back_mic_time


        # ax.plot(front_mic, front_mic_time)
        # ax.plot(back_mic, back_mic_time, "--")
        # ax.plot(front_mic, difference, ":")

        # plt.savefig("test.png")

        return mic_signal, mic_signal_time

    def old_create_diagram(self):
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

    def create_diagram(self, frequency):
        front_mic, front_s = self.create_signal(frequency)
        back_mic, back_s = self.create_signal(frequency, time_delay=self.internal_time_delay)

        # Create angles from 0 to 2π
        theta = np.linspace(0.0, 2 * np.pi, 360)
        
        # For a gradient microphone (pressure gradient/Druckgradient):
        # The response depends on cos(θ) where θ is the angle of incidence
        # Front: θ=0°, Back: θ=180°
        
        # Calculate the time delay effect for each angle
        # Sound arrives at front mic, then at back mic with angular dependence
        c = 343  # speed of sound in m/s
        wavelength = c / frequency
        k = 2 * np.pi / wavelength  # wave number
        
        # Distance between microphones (you'll need to define this)
        d = 0.01  # e.g., 0.01 meters
        
        # Phase difference for each angle
        phase_diff = k * d * np.cos(theta)
        
        # Gradient microphone response: difference between front and back
        # This creates a figure-8 (Achter/bidirectional) pattern
        r = np.abs(np.cos(theta))  # Basic figure-8 pattern
        
        # For cardioid pattern (Niere): 0.5 * (1 + cos(θ))
        # r = 0.5 * (1 + np.cos(theta))
        
        # For supercardioid: 0.37 * (1 + 1.7 * cos(θ))
        # r = 0.37 + 0.63 * np.cos(theta)
        
        # Normalize to 0-1 range
        r = r / np.max(r) if np.max(r) > 0 else r

        print(r)

        fig = plt.figure(figsize=(6, 6))
        ax = fig.add_subplot(111, projection='polar')
        
        ax.plot(theta, r, linewidth=2)
        ax.fill(theta, r, alpha=0.25)
        
        ax.set_rmax(1.0)
        ax.set_ylim(0, 1.0)
        ax.set_theta_offset(np.pi/2)  # 0° at top (front of mic)
        ax.set_theta_direction(-1)  # Clockwise
        ax.set_title(f"Gradient Microphone Pattern @ {frequency}Hz", pad=20)
        ax.grid(True)
        
        plt.tight_layout()
        plt.savefig("test.png", dpi=150)