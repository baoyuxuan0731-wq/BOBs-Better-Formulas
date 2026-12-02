from sympy import Matrix, Rational, symbols, zeros


def small_strain(displacement, coordinates):
    gradient = displacement.jacobian(coordinates)
    return (gradient + gradient.T) / 2


def check(name, actual, expected):
    difference = (actual - expected).applyfunc(lambda entry: entry.simplify())
    if difference != zeros(*expected.shape):
        raise AssertionError(f"{name}: expected {expected}, got {actual}")
    print(f"PASS: {name}")


def main():
    x1, x2, shear, rotation = symbols("x1 x2 shear rotation", real=True)
    a, b, c, d = symbols("a b c d", real=True)
    coordinates = (x1, x2)

    affine_strain = small_strain(Matrix([a * x1 + b * x2, c * x1 + d * x2]), coordinates)
    off_diagonal = (b + c) / 2
    check("component form", affine_strain, Matrix([[a, off_diagonal], [off_diagonal, d]]))
    check("symmetry", affine_strain, affine_strain.T)

    check("rigid translation", small_strain(Matrix([a, b]), coordinates), zeros(2))
    check(
        "infinitesimal rigid rotation",
        small_strain(Matrix([-rotation * x2, rotation * x1]), coordinates),
        zeros(2),
    )
    check(
        "simple shear",
        small_strain(Matrix([shear * x2, 0]), coordinates),
        Matrix([[0, shear / 2], [shear / 2, 0]]),
    )

    example = small_strain(Matrix([x1 / 100 + x2 / 50, -x2 / 200]), coordinates)
    expected = Matrix([[Rational(1, 100), Rational(1, 100)],
                       [Rational(1, 100), Rational(-1, 200)]])
    check("affine numerical example", example, expected)
    print(f"Example strain: {example}")


if __name__ == "__main__":
    main()
