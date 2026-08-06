from turtle import Screen, Turtle, done
from time import sleep


# -------------------------
# Configuración
# -------------------------
pantalla = Screen()
pantalla.setup(1000, 850)
pantalla.bgcolor("black")
pantalla.title("Ramo de cuatro tulipanes violetas")
pantalla.tracer(0, 0)

# Valores más altos = dibujo más lento
PAUSA_PUNTO = 0.012
PAUSA_PIEZA = 0.18


# -------------------------
# Crear tortugas
# -------------------------
def crear_tortuga():
    tortuga = Turtle()
    tortuga.hideturtle()
    tortuga.speed(0)
    return tortuga


# El orden es:
# 1. Tulipán trasero
# 2. Tulipán izquierdo
# 3. Tulipán derecho
# 4. Tulipán delantero
flores = [
    {
        "t": crear_tortuga(),
        "x": 0,
        "y": 48,
        "escala": 0.88
    },
    {
        "t": crear_tortuga(),
        "x": -72,
        "y": 0,
        "escala": 1.0
    },
    {
        "t": crear_tortuga(),
        "x": 72,
        "y": -5,
        "escala": 1.0
    },
    {
        "t": crear_tortuga(),
        "x": 0,
        "y": -38,
        "escala": 1.08
    }
]


# La última flor de la lista es la que está adelante
tortuga_frente = flores[-1]["t"]


def mantener_tulipan_al_frente():
    """
    Coloca todos los trazos y rellenos del tulipán
    delantero por encima de los demás dibujos.
    """
    lienzo = pantalla.getcanvas()

    for elemento in tortuga_frente.items:
        lienzo.tag_raise(elemento)


# -------------------------
# Utilidades
# -------------------------
def punto(flor, x, y):
    """
    Convierte las coordenadas internas de cada tulipán
    en coordenadas reales de la pantalla.
    """
    return (
        flor["x"] + x * flor["escala"],
        flor["y"] + y * flor["escala"]
    )


def mover(tortuga, x, y):
    tortuga.penup()
    tortuga.goto(x, y)
    tortuga.pendown()


def bezier(inicio, c1, c2, final, valor):
    """
    Calcula un punto de una curva Bézier cúbica.
    """
    x0, y0 = inicio
    c1x, c1y = c1
    c2x, c2y = c2
    x, y = final

    u = 1 - valor

    px = (
        u**3 * x0
        + 3 * u**2 * valor * c1x
        + 3 * u * valor**2 * c2x
        + valor**3 * x
    )

    py = (
        u**3 * y0
        + 3 * u**2 * valor * c1y
        + 3 * u * valor**2 * c2y
        + valor**3 * y
    )

    return px, py


def curva_simultanea(segmentos, pasos=40, pausa=PAUSA_PUNTO):
    """
    Dibuja varias curvas al mismo tiempo.

    Cada segmento contiene:
    tortuga, control 1, control 2 y punto final.
    """
    inicios = [
        segmento[0].position()
        for segmento in segmentos
    ]

    for i in range(1, pasos + 1):
        valor = i / pasos

        for inicio, segmento in zip(inicios, segmentos):
            tortuga, c1, c2, final = segmento

            x, y = bezier(
                inicio,
                c1,
                c2,
                final,
                valor
            )

            tortuga.goto(x, y)

        # El tulipán delantero permanece encima
        mantener_tulipan_al_frente()

        pantalla.update()
        sleep(pausa)


# -------------------------
# Pétalos simultáneos
# -------------------------
def petalo_grupo(
    base_izq,
    punta,
    base_der,
    c1,
    c2,
    c3,
    c4,
    borde,
    relleno,
    grosor=2
):
    datos_flores = []

    for flor in flores:
        tortuga = flor["t"]

        bi = punto(flor, *base_izq)
        p = punto(flor, *punta)
        bd = punto(flor, *base_der)

        controles = (
            punto(flor, *c1),
            punto(flor, *c2),
            punto(flor, *c3),
            punto(flor, *c4)
        )

        mover(tortuga, *bi)

        tortuga.color(borde, relleno)
        tortuga.pensize(grosor)
        tortuga.begin_fill()

        datos_flores.append(
            (flor, bi, p, bd, controles)
        )

    # Suben hacia la punta
    curva_simultanea([
        (
            flor["t"],
            controles[0],
            controles[1],
            punta_real
        )
        for flor, bi, punta_real, bd, controles in datos_flores
    ])

    # Bajan por el otro costado
    curva_simultanea([
        (
            flor["t"],
            controles[2],
            controles[3],
            base_derecha
        )
        for flor, bi, p, base_derecha, controles in datos_flores
    ])

    # Cierre suave de la base
    cierre_c1 = (
        base_der[0] - 8,
        base_der[1] - 6
    )

    cierre_c2 = (
        base_izq[0] + 8,
        base_izq[1] - 6
    )

    curva_simultanea([
        (
            flor["t"],
            punto(flor, *cierre_c1),
            punto(flor, *cierre_c2),
            base_izquierda
        )
        for flor, base_izquierda, p, bd, controles in datos_flores
    ], pasos=20)

    for flor in flores:
        flor["t"].end_fill()

    mantener_tulipan_al_frente()

    pantalla.update()
    sleep(PAUSA_PIEZA)


# -------------------------
# Figuras simultáneas
# -------------------------
def figura_grupo(
    inicio,
    curvas,
    borde,
    relleno,
    grosor=2
):
    for flor in flores:
        tortuga = flor["t"]

        mover(
            tortuga,
            *punto(flor, *inicio)
        )

        tortuga.color(borde, relleno)
        tortuga.pensize(grosor)
        tortuga.begin_fill()

    for datos in curvas:
        c1 = datos[0], datos[1]
        c2 = datos[2], datos[3]
        final = datos[4], datos[5]

        curva_simultanea([
            (
                flor["t"],
                punto(flor, *c1),
                punto(flor, *c2),
                punto(flor, *final)
            )
            for flor in flores
        ], pasos=35)

    for flor in flores:
        flor["t"].end_fill()

    mantener_tulipan_al_frente()

    pantalla.update()
    sleep(PAUSA_PIEZA)


# -------------------------
# Detalles simultáneos
# -------------------------
def detalle_grupo(inicio, c1, c2, final):
    for flor in flores:
        tortuga = flor["t"]

        tortuga.color("#EDC5FF")
        tortuga.pensize(2)

        mover(
            tortuga,
            *punto(flor, *inicio)
        )

    curva_simultanea([
        (
            flor["t"],
            punto(flor, *c1),
            punto(flor, *c2),
            punto(flor, *final)
        )
        for flor in flores
    ], pasos=30)


# -------------------------
# TALLOS DEL RAMO
# Se dibujan primero para quedar
# detrás de las flores.
# -------------------------
finales_x = (-7, -3, 3, 7)
segmentos_tallos = []

for flor, final_x in zip(flores, finales_x):
    tortuga = flor["t"]
    inicio = punto(flor, 0, 18)

    mover(tortuga, *inicio)

    tortuga.color("#2DA52D")
    tortuga.pensize(12)

    # Baja casi recto al principio
    control1 = (
        inicio[0] * 0.95,
        inicio[1] - 72
    )

    # Después se dirige hacia el centro del ramo
    control2 = (
        final_x + (inicio[0] - final_x) * 0.23,
        -165
    )

    # Los cuatro tallos terminan juntos
    final = (
        final_x,
        -260
    )

    segmentos_tallos.append(
        (
            tortuga,
            control1,
            control2,
            final
        )
    )


curva_simultanea(
    segmentos_tallos,
    pasos=80,
    pausa=PAUSA_PUNTO
)

sleep(PAUSA_PIEZA)


# -------------------------
# PÉTALOS DE ATRÁS
# -------------------------
petalos_atras = [
    {
        "base_izq": (-26, 28),
        "punta": (-52, 142),
        "base_der": (-2, 28),

        "c1": (-42, 52),
        "c2": (-58, 102),
        "c3": (-42, 122),
        "c4": (-16, 72),

        "borde": "#5B007A",
        "relleno": "#7E00A8"
    },
    {
        "base_izq": (-14, 28),
        "punta": (0, 175),
        "base_der": (14, 28),

        "c1": (-22, 62),
        "c2": (-16, 128),
        "c3": (16, 128),
        "c4": (22, 62),

        "borde": "#6F0096",
        "relleno": "#9732CC"
    },
    {
        "base_izq": (2, 28),
        "punta": (52, 142),
        "base_der": (26, 28),

        "c1": (16, 72),
        "c2": (42, 122),
        "c3": (58, 102),
        "c4": (42, 52),

        "borde": "#5B007A",
        "relleno": "#7E00A8"
    }
]


for petalo in petalos_atras:
    petalo_grupo(**petalo)


# -------------------------
# BASE / COPA DEL TULIPÁN
# -------------------------
figura_grupo(
    inicio=(-34, 18),

    curvas=[
        (-42, 22, -56, 34, -54, 52),

        (-28, 44, -10, 28, 0, 22),

        (10, 28, 28, 44, 54, 52),

        (56, 34, 42, 22, 34, 18),

        (18, 12, -18, 12, -34, 18)
    ],

    borde="#5A0075",
    relleno="#76009C"
)


# -------------------------
# PÉTALOS DEL FRENTE
# -------------------------
petalos_frente = [
    {
        "base_izq": (-28, 22),
        "punta": (-26, 124),
        "base_der": (0, 20),

        "c1": (-34, 42),
        "c2": (-40, 88),
        "c3": (-24, 100),
        "c4": (-8, 52),

        "borde": "#B048E8",
        "relleno": "#CB77FF"
    },
    {
        "base_izq": (-16, 22),
        "punta": (0, 146),
        "base_der": (16, 22),

        "c1": (-20, 54),
        "c2": (-12, 102),
        "c3": (12, 102),
        "c4": (20, 54),

        "borde": "#DAA7FF",
        "relleno": "#BC4BF2"
    },
    {
        "base_izq": (0, 20),
        "punta": (26, 124),
        "base_der": (28, 22),

        "c1": (8, 52),
        "c2": (24, 100),
        "c3": (40, 88),
        "c4": (34, 42),

        "borde": "#9415D2",
        "relleno": "#AE2BF2"
    }
]


for petalo in petalos_frente:
    petalo_grupo(**petalo)


# -------------------------
# DETALLES INTERNOS
# -------------------------
detalle_grupo(
    inicio=(-2, 28),
    c1=(-8, 56),
    c2=(-12, 94),
    final=(-14, 116)
)


detalle_grupo(
    inicio=(2, 28),
    c1=(8, 56),
    c2=(12, 94),
    final=(14, 116)
)


detalle_grupo(
    inicio=(0, 28),
    c1=(0, 58),
    c2=(0, 102),
    final=(0, 132)
)


mantener_tulipan_al_frente()
pantalla.update()

done()