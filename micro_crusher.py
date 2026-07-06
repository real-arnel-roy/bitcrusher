import matplotlib.pyplot as plt
import numpy as np

# ===========================

SAMPLE_RATE = 44100
DURATION = 0.02
FUNDAMENTAL_FREQ = 440
HARMONIC_FREQ = 880

BIT_DEPTH = 7
DOWNSAMPLE_FACTOR = 4


# =========================


def generate_signal():
    num_samples = int(SAMPLE_RATE * DURATION)

    time = np.linspace(0, DURATION, num_samples, endpoint=False)

    fundamental = np.sin(2 * np.pi * FUNDAMENTAL_FREQ * time)

    harmonic = np.sin(2 * np.pi * HARMONIC_FREQ * time)

    signal = (fundamental + harmonic) / 2

    return time, signal


def quantize_signal(signal, bit_depth):
    levels = 2**bit_depth
    quantized_signal = np.round(signal * (levels - 1)) / (levels - 1)
    quantized_signal = np.clip(quantized_signal, -1, 1)
    return quantized_signal


def main():
    time, signal = generate_signal()
    quantized_signal = quantize_signal(signal, BIT_DEPTH)

    plt.figure(figsize=(10, 4))

    plt.plot(time, signal, label="Original", linewidth=2)

    plt.plot(time, quantized_signal, label=f"{BIT_DEPTH}-Bit", linewidth=2)

    plt.title("Bit Depth Reduction")

    plt.xlabel("Time (seconds)")

    plt.ylabel("Amplitude")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.show()


if __name__ == "__main__":
    main()
