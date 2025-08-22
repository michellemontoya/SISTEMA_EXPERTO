# =========================================
# 🔧 Sistema Experto: Diagnóstico Automotriz
# =========================================

def diagnosticar_auto():
    print("\n=========================================")
    print("   🔎 BIENVENIDO AL DIAGNÓSTICO AUTOMOTRIZ")
    print("=========================================\n")

    arranca = input("🚗 ¿El vehículo logra encender? (si/no): ").strip().lower()

    if arranca == "no":
        tablero = input("💡 ¿Las luces del tablero funcionan? (si/no): ").strip().lower()
        if tablero == "no":
            print("\n👉 Posible causa detectada: ⚡ Batería descargada.\n")
        else:
            print("\n👉 Posible causa detectada: 🔧 Falla en el motor de arranque.\n")
    else:
        apaga = input("⛽ ¿El vehículo se apaga al acelerar? (si/no): ").strip().lower()
        if apaga == "si":
            print("\n👉 Posible causa detectada: ⛽ Problema en el suministro de combustible.\n")
        else:
            humo = input("💨 ¿El vehículo expulsa humo por el escape? (si/no): ").strip().lower()
            if humo == "si":
                color = input("🎨 ¿Qué color tiene el humo? (negro/blanco/otro): ").strip().lower()
                if color == "negro":
                    print("\n👉 Posible causa detectada: 🔥 Mezcla rica de combustible.\n")
                elif color == "blanco":
                    print("\n👉 Posible causa detectada: 💧 Falla en la junta de culata.\n")
                else:
                    print("\n⚠️  No se encontró una causa para ese tipo de humo.\n")
            else:
                print("\n✅ El vehículo no presenta síntomas de fallas registradas.\n")


# ===============================
# Programa principal
# ===============================
if __name__ == "__main__":
    diagnosticar_auto()
