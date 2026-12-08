import argparse
import ollama

def main():
    parser = argparse.ArgumentParser(description="Genera texto amb ollama.")
    parser.add_argument("prompt", type=str, nargs="?", default=None, help="El prompt a generar.") 
    parser.add_argument("--vegades", type=int, default=5, help="Número de repeticions del prompt.")
    parser.add_argument("--temperature", type=float, default=0.8, help="Temperatura del model.")
    parser.add_argument("--seed", type=int, help="Sembra per reproduir els resultats.")
    parser.add_argument("--top_k", type=int, help="Top k.")
    parser.add_argument("--top_p", type=float, help="Top p.")
    parser.add_argument("--num_ctx", type=int, default=2048, help="Mida del context.")
    parser.add_argument("--fitxer", nargs="?", default=None, help="Fitxer de text per llegir el prompt.")
    parser.add_argument("--num_predict", type=int, default=10, help="Número de predict.")
    parser.add_argument("--model", type=str, default="gemma3:4b", help="Model a utilitzar.")
    args = parser.parse_args()

    if args.fitxer is not None:
        with open(args.fitxer, "r", encoding="utf-8") as f:
            args.prompt = f.read()
    elif args.prompt is None:
        parser.error("cal indicar un prompt o --fitxer")

    options = {
        "vegades": args.vegades,
        "temperature": args.temperature,
        "num_ctx": args.num_ctx,
        "num_predict": args.num_predict
    }

    if args.seed is not None:
        options["seed"] = args.seed
    if args.top_k is not None:
        options["top_k"] = args.top_k
    if args.top_p is not None:
        options["top_p"] = args.top_p

    print(f"Prompt: {args.prompt}")
    if args.fitxer is not None:
        print(f"fitxer: {args.fitxer}")
    else:
        print("fitxer: None")
    print(f"model: {args.model}")
    print(f"vegades: {options['vegades']}")
    print(f"temperature: {options['temperature']}")
    print(f"num_ctx: {options['num_ctx']}")
    print(f"num_predict: {options['num_predict']}")
    if args.top_k is not None:
        print(f"top_k: {options['top_k']}")
    if args.top_p is not None:
        print(f"top_p: {options['top_p']}")

    for i in range(1, args.vegades + 1):
        response = ollama.generate(
            model=args.model,
            prompt=args.prompt,
            options=options
        )
        print(f"{i}. {response['response']}")
        print(f"eval_count: {response.get('eval_count', 0)}")
        print(f"tokens/s: {response.get('eval_count', 0) / response.get('eval_duration', 1) * 1e9}")
if __name__ == "__main__":
    main()