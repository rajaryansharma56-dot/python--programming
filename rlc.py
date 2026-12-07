import argparse
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal


def analyse(R, L, C):
    wn = 1 / np.sqrt(L * C)                # natural frequency (rad/s)
    zeta = (R / 2) * np.sqrt(C / L)        # damping ratio

    if np.isclose(zeta, 1):
        kind = "Critically damped"
    elif zeta < 1:
        kind = "Underdamped"
    else:
        kind = "Overdamped"

    # Series RLC, output across the capacitor: H(s) = 1 / (LC s^2 + RC s + 1)
    sys = signal.lti([1], [L * C, R * C, 1])

    slowest = np.min(np.abs(sys.poles.real))
    tmax = 6 / slowest if slowest > 1e-9 else 20 / wn
    t, y = signal.step(sys, T=np.linspace(0, tmax, 3000))

    overshoot = max(0.0, (y.max() - 1) * 100)
    outside = np.where(np.abs(y - 1) > 0.02)[0]          # 2% band
    settling = t[outside[-1]] if len(outside) else 0.0

    return dict(wn=wn, zeta=zeta, kind=kind, overshoot=overshoot,
                settling=settling, t=t, y=y)


def main():
    p = argparse.ArgumentParser(description="Series RLC step-response analyzer")
    p.add_argument("-R", type=float, default=20, help="Resistance (ohm)")
    p.add_argument("-L", type=float, default=0.01, help="Inductance (H)")
    p.add_argument("-C", type=float, default=10e-6, help="Capacitance (F)")
    a = p.parse_args()

    r = analyse(a.R, a.L, a.C)
    print(f"Type            : {r['kind']}")
    print(f"Natural freq    : {r['wn']:.2f} rad/s")
    print(f"Damping ratio   : {r['zeta']:.3f}")
    print(f"Overshoot       : {r['overshoot']:.2f} %")
    print(f"Settling (2%)   : {r['settling'] * 1000:.3f} ms")

    plt.plot(r["t"] * 1000, r["y"], lw=2)
    plt.axhline(1, ls="--", c="gray")
    plt.title(f"{r['kind']} (ζ = {r['zeta']:.2f})")
    plt.xlabel("Time (ms)")
    plt.ylabel("Capacitor voltage (V)")
    plt.grid(alpha=0.3)
    plt.savefig("response.png", dpi=150)
    plt.show()


if __name__ == "__main__":
    main()
