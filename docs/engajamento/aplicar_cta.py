# Aplica chamadas para ação (CTA) e hashtags revisadas nas descrições.
# Uso: python3 cta.py <pasta episodios>   (idempotente: pula arquivo que já tem "💬")
import sys, re, pathlib
base = pathlib.Path(sys.argv[1])

Q = {
 "ep01": "Você conhecia essa história? Na sua casa contam igual ou de outro jeito?",
 "ep02": "Se você fosse Obatalá, teria aceitado o vinho de palma? Fala aqui 👇",
 "ep03": "Você já sabia por que Obatalá é o orixá do branco?",
 "ep04": "Quem tem razão: Obatalá ou Oduduwa? Comenta o seu lado 👇",
 "ep05": "Oduduwa foi rei, ancestral ou divindade? Qual versão você conhecia?",
 "ep06": "Você sabia que, nessa história, os humanos foram feitos de barro? Que outra história parecida você conhece?",
 "ep07": "Por que será que Nanã é a senhora da lama? Conta o que você sabe 👇",
 "ep08": "Exu é o mensageiro, e sem ele nada acontece. Você sabia disso?",
 "ep09": "Você sabia que, em uma das versões, Exu foi o primeiro a ser criado?",
 "ep10": "Ogum abriu caminho com o ferro. Qual caminho você queria ver aberto?",
 "ep11": "Ogum ferreiro ou Ogum guerreiro: qual lado dele você conhecia?",
 "ep12": "Você conhecia a história de quando o céu era perto da terra? Será que é por isso que ele ficou longe?",
 "ep13": "Você imaginava que o pilão tinha um inventor nas histórias dos orixás?",
 "ep14": "Você sabia que Xangô foi rei de Oyó? Comenta o que mais te surpreendeu 👇",
 "ep15": "Kaô! Você conhecia essa origem de Xangô?",
 "ep16": "Eparrei! Quem é mais forte nessa história: Oyá ou Xangô?",
 "ep17": "Você sabia que Oyá tem uma história como mulher búfalo?",
 "ep18": "Time Ogum ou time Xangô? Comenta o seu 👇",
 "ep19": "O que Obá fez pela coroa foi coragem ou foi engano? Fala o que você acha 👇",
 "ep20": "Você conhecia a história do raio que caiu no palácio?",
 "ep21": "Por que você acha que Oxalufã foi parar na prisão? Chuta aqui antes da Parte 2 👇",
 "ep22": "Obá Kossô: o rei não morreu. Você já tinha ouvido essa frase?",
 "ep23": "Você imaginava esse final para Oxalufã?",
 "ep24": "Odoyá! Você sabia que Iemanjá é chamada de mãe das águas nessa tradição?",
 "ep25": "Você sabia que, na origem, Iemanjá era ligada a um rio, e não ao mar?",
 "ep26": "Ora yê yê ô! Você sabia que foi Oxum, com o mel, que trouxe Ogum de volta?",
 "ep27": "O que você sabia sobre Oxum antes deste vídeo?",
 "ep28": "Você sabia que, sem Oxum, a reunião dos orixás não deu certo?",
 "ep29": "Você já conhecia Logunedé? Comenta se já tinha ouvido falar 👇",
 "ep30": "Da próxima vez que vir um arco-íris, vai lembrar de Oxumaré? 🌈",
 "ep31": "Serpente ou arco-íris: como você conhecia Oxumaré?",
 "ep32": "Você acertaria o pássaro gigante com uma flecha só?",
 "ep33": "Okê arô! Você sabia por que Oxóssi é o caçador de uma flecha só?",
 "ep34": "Você sabia que, nas histórias, as folhas têm um dono? Qual folha você conhece?",
 "ep35": "Você já tinha ouvido falar de Ossaim, o guardião da mata?",
 "ep36": "Quem você acha que espalhou as folhas nessa história? Comenta 👇",
 "ep37": "Euá é uma das orixás menos conhecidas. Você já tinha ouvido falar dela?",
 "ep38": "Por que Omolu se cobre de palha? Você sabia dessa história?",
 "ep39": "Você sabia que Omolu foi criado por Iemanjá?",
 "ep40": "Você conhecia a história do vento que revelou Omolu?",
 "ep41": "Você sabia que a árvore Iroko é ligada ao tempo?",
 "ep42": "Os Ibejis enganaram a Morte. Você conhecia essa história?",
 "ep43": "Você sabia que os Ibejis são gêmeos sagrados? Marca aqui um gêmeo ou uma gêmea 👇",
 "ep44": "De que cor você viu o chapéu de Exu? Comenta 👇",
 "ep45": "Você já tinha ouvido falar de Olokun, a senhora do fundo do mar?",
 "ep46": "Quem você acha que venceu o desafio: Olokun ou o camaleão?",
 "ep47": "Você sabia que Oraniã fundou Oyó?",
 "ep48": "Você sabia que os reinos iorubás vieram dos filhos de Oduduwa?",
 "ep49": "Se você pudesse escolher a sua cabeça na casa de Ajalá, qual escolheria?",
 "ep50": "Você acredita que cada um escolhe o próprio destino? Comenta 👇",
 "ep51": "Você conhecia Aganju, o vulcão de Oyó?",
 "ep52": "Você sabia que o povo Jeje conta a criação de outro jeito? Qual versão você conhecia?",
 "ep53": "Você já tinha ouvido falar de Dan, a serpente do arco-íris?",
 "ep54": "Você sabia que, na nação Angola, a senhora do mar se chama Kaiala?",
 "ep55": "Você conhecia Tempo, o senhor das árvores, da nação Angola?",
 "d01": "Antes deste vídeo, você achava que candomblé e umbanda eram a mesma coisa?",
 "d02": "Você já ouviu alguém dizer que Exu é o diabo? Comenta 👇",
 "d03": "Quantos orixás você achava que existiam? Chuta um número 👇",
 "d04": "Você já tinha ouvido falar de Olodumarê?",
 "d05": "Você sabia de onde vieram os orixás?",
 "d06": "Você veste branco na sexta-feira? Conta pra gente 👇",
 "d07": "Você veste branco no Ano Novo? Sabia de onde vem esse costume?",
 "d08": "Você também achava que Iemanjá era uma sereia?",
 "d09": "Você sabia por que Oxum é ligada ao ouro e ao rio?",
 "d10": "Axé! Você usa essa palavra? Em que situação? 👇",
 "d11": "Odoyá, Kaô ou Eparrei: qual dessas saudações você já conhecia?",
 "d12": "Você sabia que o candomblé tem nações diferentes?",
 "d13": "Você sabia que o acarajé tem uma ligação com um orixá?",
 "d14": "Você sabia dessa ligação entre o samba e o terreiro?",
 "d15": "Qual dessas palavras você fala sem saber que é africana? 👇",
}

GENERIC = {"#mitologia","#orixás","#orixas","#iorubá","#ioruba","#mitologiaafricana","#historia",
 "#shorts","#candomblé","#candomble","#umbanda","#curiosidades","#culturaafrobrasileira","#bahia",
 "#fyp","#viral","#nações","#nacoes","#mitologiaiorubá"}

def tags_for(key, old):
    old = re.findall(r"#\S+", old)
    spec = [t for t in old if t.lower() not in GENERIC]
    s = spec[0] if spec else None
    if key.startswith("d"):
        out = ["#candomblé", "#umbanda", s or "#orixás", "#curiosidades", "#fyp"]
    else:
        out = ["#orixás", "#candomblé", "#mitologiaafricana", s or "#mitologia", "#fyp"]
    seen=[]; [seen.append(t) for t in out if t not in seen]
    return " ".join(seen)

def cta_lines(key, title):
    q = Q[key]
    if key.startswith("d"):
        follow = "👉 Manda a sua dúvida nos comentários: ela pode virar o próximo vídeo. Segue o canal para não perder."
        like = "❤️ Curte se você aprendeu algo novo e compartilha com quem tem essa dúvida."
    elif title.startswith("A Criação") or title.startswith("Nações"):
        follow = "👉 Segue o canal: a próxima parte da saga já está chegando."
        like = "❤️ Curte se você não conhecia essa história e salva para ver a saga inteira."
    else:
        follow = "👉 Segue o canal e comenta qual orixá você quer ver na próxima Origem."
        like = "❤️ Curte se você não conhecia essa história e manda para alguém que precisa ver."
    return [f"💬 {q}", like, follow]

files = sorted(base.glob("ep*/texto/descricao.txt")) + sorted(base.glob("duvidas/d*/texto/descricao.txt"))
for f in files:
    key = f.parent.parent.name
    txt = f.read_text(encoding="utf-8")
    if "💬" in txt or key not in Q:
        print("pulado", key); continue
    lines = txt.rstrip("\n").split("\n")
    title = lines[0]
    # bloco CTA logo depois do 1º parágrafo de sinopse (antes de "Fontes")
    try: i = next(n for n,l in enumerate(lines) if l.startswith("Fontes"))
    except StopIteration: i = 3
    # remove linha vazia antes de Fontes e insere bloco
    block = cta_lines(key, title) + [""]
    lines = lines[:i] + block + lines[i:]
    # hashtags: última linha que começa com #
    for n in range(len(lines)-1, -1, -1):
        if lines[n].startswith("#"):
            lines[n] = tags_for(key, lines[n]); break
    f.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("ok", key)
