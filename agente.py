import traceback
from interfaz import iniciar_interfaz


def main():
    print("🟢 Iniciando Agente de Antuan…")

    try:
        iniciar_interfaz()

    except KeyboardInterrupt:
        print("\n🟡 El agente se cerró manualmente.")

    except Exception as e:
        print("\n❌ Error crítico al iniciar la interfaz:")
        print(f"   → {e}")
        print("📄 Traza completa del error:")
        print(traceback.format_exc())

    finally:
        print("🔚 Agente finalizado.")


if __name__ == "__main__":
    main()
