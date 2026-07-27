import os
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from pyflux.core.block import Signal, ActionBlock, FunctionalBlock, ResamplingBlock
from pyflux.core.chain import Chain


script_dir = Path(__file__).resolve().parent
os.chdir(script_dir)


# ----------------------------------------------------
# Fake hardware
# ----------------------------------------------------

class FakeFunctionGenerator:
    def __init__(self):
        self.output_sample_rate = 1e9
        self.waveform = None
        self.frequency = None

    def send_arbitrary(self, samples, freq, amplitude, offset):
        self.waveform = samples
        self.frequency = freq
        self.amplitude = amplitude
        self.offset = offset

        print("Fake AWG:")
        print(f"  Frequency: {freq} Hz")
        print(f"  Samples: {len(samples)}")
        print(f"  Amplitude: {amplitude}")
        print(f"  Offset: {offset}")


class FakeOscilloscope:
    def __init__(self, fn_generator):
        self.fn_generator = fn_generator
        self.input_sample_rate = 1e9

    def measure_waveform(self, channel):

        waveform = self.fn_generator.waveform.copy()

        # no noise
        time = np.arange(len(waveform))

        return time, waveform


# ----------------------------------------------------
# Your original blocks
# ----------------------------------------------------

class SendArbWaveform(ActionBlock):
    def __init__(self, fs, fn_generator_driver, waveform_data,
                 freq, amplitude, offset):
        super().__init__(fs)

        self.driver = fn_generator_driver
        self.waveform_data = waveform_data
        self.freq = freq
        self.amplitude = amplitude
        self.offset = offset

    def action(self, x):

        self.driver.send_arbitrary(
            samples=self.waveform_data,
            freq=self.freq,
            amplitude=self.amplitude,
            offset=self.offset
        )


class MeasureSine(ActionBlock):
    def __init__(self, fs, osc_driver, channel):
        super().__init__(fs)

        self.driver = osc_driver
        self.channel = channel

    def action(self, x):

        _, x.data = self.driver.measure_waveform(
            channel=self.channel
        )

        x.sampling_rate = self.driver.input_sample_rate


class ResampleWaveform(ResamplingBlock):

    def __init__(self, fs_in, fs_out):
        super().__init__(fs_in, fs_out)

    def resample(self, x):

        x.sampling_rate = self.fs_out

        return x


class DisplayWaveform(FunctionalBlock):

    def __init__(self, fs):
        super().__init__(fs)

    def transform(self, x):

        plt.figure(figsize=(10,4))

        plt.plot(x.data)

        plt.title("Measured Waveform Simulation")
        plt.xlabel("Sample Number")
        plt.ylabel("Amplitude")
        plt.grid()

        plt.show()

        return x


# ----------------------------------------------------
# Run simulation
# ----------------------------------------------------

if __name__ == "__main__":

    waveform_data = np.loadtxt("current_sample.txt")

    FREQS = [2e5]

    fn_gen = FakeFunctionGenerator()
    osc = FakeOscilloscope(fn_gen)


    for f in FREQS:

        print(f"Starting waveform at {f} Hz")

        main_pipe = Chain(chain=[

            SendArbWaveform(
                fs=fn_gen.output_sample_rate,
                fn_generator_driver=fn_gen,
                waveform_data=waveform_data,
                freq=f,
                amplitude=1.0,
                offset=0.0
            ),

            ResampleWaveform(
                fs_in=fn_gen.output_sample_rate,
                fs_out=osc.input_sample_rate
            ),

            MeasureSine(
                fs=osc.input_sample_rate,
                osc_driver=osc,
                channel=3
            ),

            DisplayWaveform(
                fs=osc.input_sample_rate
            )

        ])


        x = Signal(
            data=None,
            sampling_rate=fn_gen.output_sample_rate
        )

        main_pipe.run(x)