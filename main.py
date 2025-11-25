from game.character.mario import Mario
from game.character.luigi import Luigi
from game.enemy.goomba import Goomba
from game.enemy.koopa_troopa import KoopaTroopa
import time
import os
import random


def limpiar_pantalla():
    """Limpia la pantalla de la consola"""
    os.system('cls' if os.name == 'nt' else 'clear')


# Clase extendida para Mario con sistema de poderes
class MarioConPoderes(Mario):
    def __init__(self, nombre, posicion_x, posicion_y):
        super().__init__(nombre, posicion_x, posicion_y)
        self.tiene_poder_fuego = False
        self.consumio_flor = False
    
    def consumir_flor(self):
        print(f"\n🌸 ¡{self.nombre} comió una flor de fuego y obtuvo el poder de lanzar fuego!")
        self.consumio_flor = False
        self.tiene_poder_fuego = True
    
    def lanzar_fuego(self):
        if self.tiene_poder_fuego:
            super().lanzar_fuego()
        else:
            print(f"\n❌ {self.nombre} no tiene el poder de lanzar fuego. ¡Necesita encontrar una flor de fuego primero!")


# Clase extendida para Luigi con sistema de poderes
class LuigiConPoderes(Luigi):
    def __init__(self, nombre, posicion_x, posicion_y):
        super().__init__(nombre, posicion_x, posicion_y)
        self.tiene_poder_fuego = False
        self.consumio_hongo = False
    
    def consumir_hongo(self):
        print(f"\n🍄 {self.nombre} comió un hongo y obtuvo poderes especiales!")
        self.consumio_hongo = True
        self.tiene_poder_fuego = True
    
    def usar_hongo(self):
        if not self.consumio_hongo:
            self.consumir_hongo()
        else:
            print(f"\n❌ {self.nombre} ya consumió un hongo. No puede consumir más.")
    
    def lanzar_fuego(self):
        if self.tiene_poder_fuego:
            print(f"{self.nombre} lanza una bola de fuego desde ({self.posicion_x}, {self.posicion_y}).")
        else:
            print(f"\n❌ {self.nombre} no tiene el poder de lanzar fuego. ¡Necesita comer un hongo primero!")


def generar_encuentro_aleatorio(tipo_personaje='general'):
    """Genera un encuentro aleatorio según el tipo de personaje"""
    if tipo_personaje == 'mario':
        encuentro = random.choice(['flor_fuego', 'flor_fuego', 'nada'])
    elif tipo_personaje == 'luigi':
        encuentro = random.choice(['hongo', 'hongo', 'nada'])
    else:
        encuentro = random.choice(['hongo', 'flor_fuego', 'nada'])
    return encuentro


def mostrar_encuentro(personaje_nombre, tipo_encuentro):
    """Muestra el encuentro al jugador"""
    if tipo_encuentro == 'hongo':
        print(f"\n🍄✨ ¡{personaje_nombre} encontró un HONGO!")
        return 'hongo'
    elif tipo_encuentro == 'flor_fuego':
        print(f"\n🌸✨ ¡{personaje_nombre} encontró una FLOR DE FUEGO!")
        return 'flor_fuego'
    else:
        print(f"\n💨 {personaje_nombre} no encontró nada especial...")
        return 'nada'


def mostrar_menu_principal():
    limpiar_pantalla()
    print("\n" + "="*40)
    print("        🎮 SUPER MARIO GAME 🎮")
    print("="*40)
    print("¿A quién deseas controlar?")
    print("1. 🔴 Mario")
    print("2. 🟢 Luigi")
    print("3. 👿 Goomba")
    print("4. 🐢 Koopa Troopa")
    print("0. Salir")
    print("="*40 + "\n")


def menu_mario(mario):
    limpiar_pantalla()
    print("\n" + "="*40)
    print("           🔴 MARIO 🔴")
    print("="*40)
    estado = "SIN PODER" if not mario.tiene_poder_fuego else "🌸 CON PODER DE FUEGO 🌸"
    print(f"Estado: {estado}")
    print("¿Qué deseas hacer?")
    print("1. Mover (Izquierda/Derecha)")
    print("2. Saltar")
    print("3. Lanzar fuego")
    print("4. Buscar encuentro")
    print("0. Volver al menú principal")
    print("="*40 + "\n")


def menu_luigi(luigi):
    limpiar_pantalla()
    print("\n" + "="*40)
    print("           🟢 LUIGI 🟢")
    print("="*40)
    estado = "SIN PODER" if not luigi.tiene_poder_fuego else "🍄 CON PODER ESPECIAL 🍄"
    print(f"Estado: {estado}")
    print("¿Qué deseas hacer?")
    print("1. Mover (Izquierda/Derecha)")
    print("2. Saltar")
    print("3. Lanzar fuego")
    print("4. Buscar encuentro")
    print("0. Volver al menú principal")
    print("="*40 + "\n")


def menu_goomba():
    limpiar_pantalla()
    print("\n" + "="*40)
    print("           👿 GOOMBA 👿")
    print("="*40)
    print("¿Qué deseas hacer?")
    print("1. Mover (Izquierda/Derecha)")
    print("2. Atacar a Mario")
    print("3. Buscar encuentro")
    print("0. Volver al menú principal")
    print("="*40 + "\n")


def menu_koopa():
    limpiar_pantalla()
    print("\n" + "="*40)
    print("        🐢 KOOPA TROOPA 🐢")
    print("="*40)
    print("¿Qué deseas hacer?")
    print("1. Mover (Izquierda/Derecha)")
    print("2. Atacar a Luigi (Sin casco)")
    print("3. Usar casco")
    print("4. Atacar a Luigi (Con casco)")
    print("5. Buscar encuentro")
    print("0. Volver al menú principal")
    print("="*40 + "\n")


def obtener_movimiento():
    """Solicita dirección y distancia al jugador"""
    print("\n¿Hacia dónde deseas moverte?")
    print("1. Izquierda")
    print("2. Derecha")
    direccion = input("Elige dirección: ").strip()
    
    if direccion not in ['1', '2']:
        print("❌ Dirección no válida")
        return None
    
    try:
        distancia = int(input("¿Cuántas unidades?: "))
        dx = -distancia if direccion == '1' else distancia
        return (dx, 0)
    except ValueError:
        print("❌ Distancia no válida")
        return None


def juego():
    m = MarioConPoderes('Mario', 0, 0)
    l = LuigiConPoderes('Luigi', 1, 0)
    g = Goomba('Goomba', 5, 0, danio=1)
    k = KoopaTroopa('Koopa Troopa', 8, 0, danio=2)

    while True:
        mostrar_menu_principal()
        opcion = input("Elige un personaje: ").strip()

        # === MARIO ===
        if opcion == '1':
            while True:
                menu_mario(m)
                accion = input("Elige una acción: ").strip()
                
                if accion == '1':
                    movimiento = obtener_movimiento()
                    if movimiento:
                        m.mover(movimiento[0], movimiento[1])
                elif accion == '2':
                    m.saltar()
                elif accion == '3':
                    m.lanzar_fuego()
                elif accion == '4':
                    encuentro = generar_encuentro_aleatorio('mario')
                    tipo_encuentro = mostrar_encuentro('Mario', encuentro)
                    
                    if tipo_encuentro == 'flor_fuego':
                        respuesta = input("\n¿Deseas consumir la flor de fuego? (S/N): ").strip().upper()
                        if respuesta == 'S':
                            m.consumir_flor()
                elif accion == '0':
                    break
                else:
                    print("\n❌ Acción no válida")
                
                if accion != '0':
                    time.sleep(2)

        # === LUIGI ===
        elif opcion == '2':
            while True:
                menu_luigi(l)
                accion = input("Elige una acción: ").strip()
                
                if accion == '1':
                    movimiento = obtener_movimiento()
                    if movimiento:
                        l.mover(movimiento[0], movimiento[1])
                elif accion == '2':
                    l.saltar()
                elif accion == '3':
                    l.lanzar_fuego()
                elif accion == '4':
                    encuentro = generar_encuentro_aleatorio('luigi')
                    tipo_encuentro = mostrar_encuentro('Luigi', encuentro)
                    
                    if tipo_encuentro == 'hongo':
                        respuesta = input("\n¿Deseas consumir el hongo? (S/N): ").strip().upper()
                        if respuesta == 'S':
                            l.consumir_hongo()
                elif accion == '0':
                    break
                else:
                    print("\n❌ Acción no válida")
                
                if accion != '0':
                    time.sleep(2)

        # === GOOMBA ===
        elif opcion == '3':
            while True:
                menu_goomba()
                accion = input("Elige una acción: ").strip()
                
                if accion == '1':
                    movimiento = obtener_movimiento()
                    if movimiento:
                        g.mover(movimiento[0], movimiento[1])
                elif accion == '2':
                    g.atacar('Mario')
                elif accion == '3':
                    encuentro = generar_encuentro_aleatorio('general')
                    mostrar_encuentro('Goomba', encuentro)
                elif accion == '0':
                    break
                else:
                    print("\n❌ Acción no válida")
                
                if accion != '0':
                    time.sleep(2)

        # === KOOPA TROOPA ===
        elif opcion == '4':
            while True:
                menu_koopa()
                accion = input("Elige una acción: ").strip()
                
                if accion == '1':
                    movimiento = obtener_movimiento()
                    if movimiento:
                        k.mover(movimiento[0], movimiento[1])
                elif accion == '2':
                    print("\n⚔️ Koopa Troopa ataca SIN casco")
                    k.atacar('Luigi')
                elif accion == '3':
                    k.usar_casco()
                elif accion == '4':
                    print("\n🐢 Koopa Troopa ataca CON casco")
                    k.atacar('Luigi')
                elif accion == '5':
                    encuentro = generar_encuentro_aleatorio('general')
                    mostrar_encuentro('Koopa Troopa', encuentro)
                elif accion == '0':
                    break
                else:
                    print("\n❌ Acción no válida")
                
                if accion != '0':
                    time.sleep(2)

        elif opcion == '0':
            print("\n¡Hasta luego! 👋")
            break
        else:
            print("\n❌ Opción no válida")
            time.sleep(2)


if __name__ == '__main__':
    juego()
