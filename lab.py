import argparse
import ollama

def main():
    parser = argparse.ArgumentParser(description="Genera texto amb ollama.")
    parser.add_argument("prompt", type=str, help="El prompt a generar.")
    parser.add_argument("--vegades", type=int, default=5, help="Número de repeticions del prompt.")
    parser.add_argument("--temperature", type=float, default=0.8, help="Temperatura del model.")
    parser.add_argument("--seed", type=int, help="Sembra per reproduir els resultats.")
    parser.add_argument("--top_k", type=int, help="Top k.")
    parser.add_argument("--top_p", type=float, help="Top p.")
    parser.add_argument("--num_predict", type=int, default=-1, help="Número de predict.")

    args = parser.parse_args()

    options = {
        "vegades": args.vegades,
        "temperature": args.temperature
    }

    if args.seed is not None:
        options["seed"] = args.seed
    if args.top_k is not None:
        options["top_k"] = args.top_k
    if args.top_p is not None:
        options["top_p"] = args.top_p
    if args.num_predict is not None:
        options["num_predict"] = args.num_predict
    
    print(f"Prompt: {args.prompt}")
    if args.seed is not None:
        print(f"seed: {options['seed']}")
    else:
        print("seed: None")
    print(f"vegades: {options['vegades']}")
    print(f"temperature: {options['temperature']}")
    if args.top_k is not None:
        print(f"top_k: {options['top_k']}")
    if args.top_p is not None:
        print(f"top_p: {options['top_p']}")

    for i in range(1, args.vegades + 1):
        response = ollama.generate(
            model="gemma3:4b",
            prompt=args.prompt,
            options=options
        )
        print(f"{i}. {response['response']}")
        print(f"eval_count: {response.get('eval_count', 0)}")
if __name__ == "__main__":
    main()