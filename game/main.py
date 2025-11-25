from character.mario import Mario
from character.luigi import Luigi
from enemy.goomba import Goomba
from enemy.koopa_troopa import KoopaTroopa


def demo():
    m = Mario('Mario', 0, 0)
    l = Luigi('Luigi', 1, 0)

    g = Goomba('Goomba', 5, 0, danio=1)
    k = KoopaTroopa('Koopa Troopa', 8, 0, danio=2)

    # Acciones de personajes
    m.mover(2)
    m.saltar()
    m.lanzar_fuego()

    l.mover(1)
    l.usar_hongo()

    # Acciones de enemigos
    g.mover(-1)
    g.saltar()
    g.atacar('Mario')

    k.mover(-2)
    k.usar_casco()
    k.atacar('Luigi')


if __name__ == '__main__':
    demo()
