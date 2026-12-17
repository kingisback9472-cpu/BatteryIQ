from app.model_loader import load_ev_model

model = load_ev_model()

print("\n===== EV MODEL CATEGORY INSPECTION =====")

def inspect_categories(obj, path="model"):
    if hasattr(obj, "categories_"):
        print(f"\n{path}:")
        for category in obj.categories_:
            print(list(category))

    if hasattr(obj, "named_steps"):
        for name, step in obj.named_steps.items():
            inspect_categories(step, f"{path}.{name}")

    if hasattr(obj, "transformers_"):
        for name, transformer, columns in obj.transformers_:
            inspect_categories(
                transformer,
                f"{path}.{name}"
            )

inspect_categories(model)