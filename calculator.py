"""Educational civil engineering quantity and mechanics calculator (SI units)."""
import math


def positive(*values):
    if not all(math.isfinite(v) and v > 0 for v in values):
        raise ValueError("All inputs must be finite and greater than zero.")


def concrete_volume(length, width, depth):
    """Rectangular concrete volume in m³."""
    positive(length, width, depth)
    return length * width * depth


def steel_mass(diameter_mm, length, density=7850):
    """Mass in kg of a circular steel bar."""
    positive(diameter_mm, length, density)
    return math.pi * (diameter_mm / 1000)**2 / 4 * length * density


def flow_rate(diameter_mm, velocity):
    """Full circular pipe discharge in L/s."""
    positive(diameter_mm, velocity)
    return math.pi * (diameter_mm / 1000)**2 / 4 * velocity * 1000


def uniform_load_beam(span, line_load):
    """Ideal simply supported beam under uniform load: max shear (kN), moment (kN m)."""
    positive(span, line_load)
    return line_load * span / 2, line_load * span**2 / 8


def main():
    options = {
        "1": ("Concrete volume", concrete_volume, ["Length (m)", "Width (m)", "Depth (m)"], ["Volume (m³)"]),
        "2": ("Steel bar mass", steel_mass, ["Diameter (mm)", "Length (m)"], ["Mass (kg)"]),
        "3": ("Pipe discharge", flow_rate, ["Diameter (mm)", "Velocity (m/s)"], ["Flow (L/s)"]),
        "4": ("Simply supported beam", uniform_load_beam, ["Span (m)", "Uniform load (kN/m)"], ["Maximum shear (kN)", "Maximum moment (kN m)"]),
    }
    while True:
        print("\nCivil Engineering Calculator")
        for key, (name, *_rest) in options.items():
            print(f"{key}. {name}")
        print("0. Exit")
        choice = input("Select an option: ").strip()
        if choice == "0":
            break
        if choice not in options:
            print("Invalid option.")
            continue
        _, calculate, prompts, labels = options[choice]
        try:
            result = calculate(*(float(input(f"{p}: ")) for p in prompts))
            if not isinstance(result, tuple):
                result = (result,)
            for label, value in zip(labels, result):
                print(f"{label}: {value:.3f}")
        except ValueError as error:
            print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
