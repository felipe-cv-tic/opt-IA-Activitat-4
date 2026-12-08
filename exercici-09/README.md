# Exercici 9: la mida del model

**Objectiu:** comparar un model petit i un de més gran amb els mateixos prompts i la mateixa configuració.

**Predicció (abans de començar):** en què creieu que es notarà més la diferència entre el model petit i el gran? 

**La vostra predicció:** Crec que es notara sobretot en la qualitat de les respostes i la seva extensió.

1. Descarregueu la versió d'1B paràmetres (la de 4B ja la teniu de la Preparació):

   ```
   ollama pull gemma3:1b
   ```

2. **Actualitzeu `lab.py`:** demaneu al model aquests dos canvis:
   - `--model`: el model que es fa servir (per defecte, `gemma3:4b`).
   - Després de cada resposta, imprimeix els **tokens per segon**: `eval_count / eval_duration * 1e9` (`eval_duration` és en nanosegons).

   *Pista:* després de cada resposta ha de sortir una línia nova amb els tokens per segon, calculada amb els camps `eval_count` i `eval_duration` de la resposta d'Ollama (que no mesuri el temps ell mateix).

3. **Comproveu-ho** amb aquesta ordre:

   ```powershell
   python lab.py "Hola" --vegades 1 --temperature 0 --num_predict 10 --model gemma3:1b
   ```

   Ha de mostrar els tokens generats, `prompt_eval_count` **i** els tokens per segon. Si en falta alguna cosa de les anteriors, demaneu-li al model que la recuperi.

4. Feu els quatre prompts a cada model, amb temperatura 0. Aquest bucle de PowerShell ho fa tot d'una vegada (8 execucions):

   ```powershell
   $prompts = @(
       "Quantes lletres «r» hi ha a la paraula «strawberry»?",
       "Quantes lletres «r» hi ha a la paraula «ferrocarril»?",
       "Escriu una frase en català sobre Barcelona.",
       "Quant fa 17 × 23? Explica-ho pas a pas."
   )
   foreach ($model in "gemma3:1b", "gemma3:4b") {
       foreach ($p in $prompts) {
           python lab.py $p --vegades 1 --temperature 0 --model $model
       }
   }
   ```

5. Anoteu a la taula la resposta i la velocitat (tokens per segon) de cada model. La velocitat depèn molt de l'ordinador: sense targeta gràfica serà bastant més baixa.

| Prompt | gemma3:1b | gemma3:4b |
| :- | :- | :- |
| Lletres «r» a «strawberry» (la resposta correcta és 3) |2,38.52421439495795 t/s  |2, 11.426912893785703 t/s |
| Lletres «r» a «ferrocarril» (la resposta correcta és 4) |X, 40.073896264712126 t/s |2, 13.075416386634833 t/s|
| Frase en català (s'entén? té errors?) |"Aquí tens diverses frases sobre Barcelona, de vegades", 38.97161712323845 t/s |"Aquí tens una frase sobre Barcelona: "Barcelona",12.837893353052339 t/s |
| 17 × 23 (la resposta correcta és 391) |"Certo, ecco come calcolare 17", 37.54853147693394 t/s |D'acord, anem a calcular 1, 12.534406947069705 t/s|
| Ha respost en català? |No a totes |Si, a totes |
| Velocitat (tokens per segon) |entre 37 i 40 tokens/s |entre 11 i 13 tokens/s |

## Preguntes

1. Quines diferències de qualitat observeu entre els dos models?

   **Resposta:** El model amb més parametres és melt lent d'executar pero dona millors respostes.

2. I de velocitat? Quin és l'equilibri entre mida, qualitat i recursos?

   **Resposta:** En un ordinador sense grafica dedicada el model gemma3:4b és la meitat de rapid que el d'1b parametres, pero les respostes son de millor qualitat, sobretot perquè mantè l'idioma amb el que el parles.

3. Per què creieu que comptar lletres és difícil per a un LLM? (Pista: el model veu tokens, no lletres.)

   **Resposta:** Crec que està relacionat amb la quantitat de tokens per la qual el model separa les paraules, ja que depenen de l'idioma o del context que tingui, podria confondre algunes lletres o oblidar-se d'altres.

