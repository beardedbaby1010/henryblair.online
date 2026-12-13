/* ============================================================
   ALEBANI — Albanian (Shqip) course data
   Standard Albanian (Tosk-based). 10 levels x 3 units.
   ============================================================ */

window.COURSES = window.COURSES || {};
window.COURSES.sq = {
  id: "sq", name: "Albanian", native: "Shqip", flag: "🇦🇱", lang: "sq-AL",
  levels: [
    // ============================== LEVEL 0 ==============================
    { id: 0, title: "Level 0 · Absolute Beginner", cefr: "Pre-A1",
      subtitle: "Sounds, letters, and your very first words", color: "#E4002B",
      units: [
        { id: "0.1", title: "The Albanian Alphabet & Sounds", icon: "🔤",
          grammar: {
            title: "How Albanian sounds",
            explanation: "Albanian is written almost exactly as it is pronounced. The alphabet has <strong>36 letters</strong>: 7 are vowels (<strong>a, e, ë, i, o, u, y</strong>) and 9 are two-letter consonants that count as single letters: <strong>dh, gj, ll, nj, rr, sh, th, xh, zh</strong>. Each is taught here as \"<strong>X si [word]</strong>\" (\"X as in [word]\"). Watch for: <strong>ë</strong> (a soft 'uh' like the a in 'about'), <strong>y</strong> (like German ü or French u), <strong>ç</strong> (ch), <strong>c</strong> (ts), <strong>q</strong> and <strong>gj</strong> (soft, palatal sounds a bit like 'ty' and 'dy'), <strong>rr</strong> (a strongly rolled r, versus a single tap r), and <strong>dh / th</strong> (like the English 'th' in 'this' / 'think').",
            examples: [
              { t: "çaj", en: "tea (ç sounds like 'ch')" },
              { t: "cirk", en: "circus (c sounds like 'ts')" },
              { t: "rrugë", en: "street (rr is a strong rolled r)" },
              { t: "ujë", en: "water (final ë is a soft 'uh')" }
            ]
          },
          vocab: [
            { t: "A si ari", en: "A, as in ari (bear)", ipa: "ah", hlT: ["A", "ari"], hlEn: ["A", "bear"], emoji: "🐻" },
            { t: "B si bukë", en: "B, as in bukë (bread)", ipa: "beh", hlT: ["B", "bukë"], hlEn: ["B", "bread"], emoji: "🍞" },
            { t: "C si cirk", en: "C, as in cirk (circus)", ipa: "tseh (ts)", hlT: ["C", "cirk"], hlEn: ["C", "circus"], emoji: "🎪" },
            { t: "Ç si çaj", en: "Ç, as in çaj (tea)", ipa: "cheh (ch)", hlT: ["Ç", "çaj"], hlEn: ["Ç", "tea"], emoji: "🍵" },
            { t: "D si derë", en: "D, as in derë (door)", ipa: "deh", hlT: ["D", "derë"], hlEn: ["D", "door"], emoji: "🚪" },
            { t: "Dh si dhi", en: "Dh, as in dhi (goat)", ipa: "dheh (th in 'this')", hlT: ["Dh", "dhi"], hlEn: ["Dh", "goat"], emoji: "🐐" },
            { t: "E si elefant", en: "E, as in elefant (elephant)", ipa: "eh", hlT: ["E", "elefant"], hlEn: ["E", "elephant"], emoji: "🐘" },
            { t: "Ë si ëndërr", en: "Ë, as in ëndërr (dream)", ipa: "uh (soft)", hlT: ["Ë", "ëndërr"], hlEn: ["Ë", "dream"], emoji: "💭" },
            { t: "F si flutur", en: "F, as in flutur (butterfly)", ipa: "feh", hlT: ["F", "flutur"], hlEn: ["F", "butterfly"], emoji: "🦋" },
            { t: "G si gur", en: "G, as in gur (stone)", ipa: "geh", hlT: ["G", "gur"], hlEn: ["G", "stone"], emoji: "🪨" },
            { t: "Gj si gjel", en: "Gj, as in gjel (rooster)", ipa: "gyeh (soft 'dy')", hlT: ["Gj", "gjel"], hlEn: ["Gj", "rooster"], emoji: "🐓" },
            { t: "H si hënë", en: "H, as in hënë (moon)", ipa: "heh", hlT: ["H", "hënë"], hlEn: ["H", "moon"], emoji: "🌙" },
            { t: "I si ishull", en: "I, as in ishull (island)", ipa: "ee", hlT: ["I", "ishull"], hlEn: ["I", "island"], emoji: "🏝️" },
            { t: "J si jogurt", en: "J, as in jogurt (yogurt)", ipa: "yeh", hlT: ["J", "jogurt"], hlEn: ["J", "yogurt"], emoji: "🥛" },
            { t: "K si kafe", en: "K, as in kafe (coffee)", ipa: "keh", hlT: ["K", "kafe"], hlEn: ["K", "coffee"], emoji: "☕" },
            { t: "L si lule", en: "L, as in lule (flower)", ipa: "leh", hlT: ["L", "lule"], hlEn: ["L", "flower"], emoji: "🌸" },
            { t: "Ll si llambë", en: "Ll, as in llambë (lamp)", ipa: "lleh (dark, heavy l)", hlT: ["Ll", "llambë"], hlEn: ["Ll", "lamp"], emoji: "💡" },
            { t: "M si mollë", en: "M, as in mollë (apple)", ipa: "meh", hlT: ["M", "mollë"], hlEn: ["M", "apple"], emoji: "🍎" },
            { t: "N si natë", en: "N, as in natë (night)", ipa: "neh", hlT: ["N", "natë"], hlEn: ["N", "night"], emoji: "🌃" },
            { t: "Nj si njeri", en: "Nj, as in njeri (person)", ipa: "nyeh (like ny in 'canyon')", hlT: ["Nj", "njeri"], hlEn: ["Nj", "person"], emoji: "🧍" },
            { t: "O si orë", en: "O, as in orë (clock / hour)", ipa: "oh", hlT: ["O", "orë"], hlEn: ["O", "clock"], emoji: "🕐" },
            { t: "P si pulë", en: "P, as in pulë (chicken)", ipa: "peh", hlT: ["P", "pulë"], hlEn: ["P", "chicken"], emoji: "🐔" },
            { t: "Q si qen", en: "Q, as in qen (dog)", ipa: "cheh (soft 'ty')", hlT: ["Q", "qen"], hlEn: ["Q", "dog"], emoji: "🐕" },
            { t: "R si rosë", en: "R, as in rosë (duck)", ipa: "reh (single tap)", hlT: ["R", "rosë"], hlEn: ["R", "duck"], emoji: "🦆" },
            { t: "Rr si rrugë", en: "Rr, as in rrugë (street)", ipa: "rreh (strong roll)", hlT: ["Rr", "rrugë"], hlEn: ["Rr", "street"], emoji: "🛣️" },
            { t: "S si sy", en: "S, as in sy (eye)", ipa: "seh", hlT: ["S", "sy"], hlEn: ["S", "eye"], emoji: "👁️" },
            { t: "Sh si shtëpi", en: "Sh, as in shtëpi (house)", ipa: "sheh", hlT: ["Sh", "shtëpi"], hlEn: ["Sh", "house"], emoji: "🏠" },
            { t: "T si tavolinë", en: "T, as in tavolinë (table)", ipa: "teh", hlT: ["T", "tavolinë"], hlEn: ["T", "table"], emoji: "🍽️" },
            { t: "Th si thikë", en: "Th, as in thikë (knife)", ipa: "theh (th in 'think')", hlT: ["Th", "thikë"], hlEn: ["Th", "knife"], emoji: "🔪" },
            { t: "U si ujë", en: "U, as in ujë (water)", ipa: "oo", hlT: ["U", "ujë"], hlEn: ["U", "water"], emoji: "💧" },
            { t: "V si vajzë", en: "V, as in vajzë (girl)", ipa: "veh", hlT: ["V", "vajzë"], hlEn: ["V", "girl"], emoji: "👧" },
            { t: "X si xixë", en: "X, as in xixë (spark)", ipa: "dzeh (dz as in 'adze')", hlT: ["X", "xixë"], hlEn: ["X", "spark"], emoji: "✨" },
            { t: "Xh si xhami", en: "Xh, as in xhami (mosque)", ipa: "jeh (j as in 'jam')", hlT: ["Xh", "xhami"], hlEn: ["Xh", "mosque"], emoji: "🕌" },
            { t: "Y si yll", en: "Y, as in yll (star)", ipa: "ew (like German ü)", hlT: ["Y", "yll"], hlEn: ["Y", "star"], emoji: "⭐" },
            { t: "Z si zog", en: "Z, as in zog (bird)", ipa: "zeh", hlT: ["Z", "zog"], hlEn: ["Z", "bird"], emoji: "🐦" },
            { t: "Zh si zhaba", en: "Zh, as in zhaba (frog)", ipa: "zheh (s in 'measure')", hlT: ["Zh", "zhaba"], hlEn: ["Zh", "frog"], emoji: "🐸" },
            { t: "po", en: "yes", ipa: "poh", hlT: ["po"], hlEn: ["yes"], emoji: "👍" },
            { t: "jo", en: "no", ipa: "yoh", hlT: ["jo"], hlEn: ["no"], emoji: "👎" },
            { t: "dhe", en: "and", ipa: "dheh", hlT: ["dhe"], hlEn: ["and"] }
          ],
          phrases: [
            { t: "Si thuhet kjo në shqip?", en: "How do you say this in Albanian?" },
            { t: "Edhe një herë, ju lutem.", en: "One more time, please." }
          ]
        },
        { id: "0.2", title: "Greetings & Courtesy", icon: "👋",
          grammar: {
            title: "Formal vs. informal 'you'",
            explanation: "Albanian has an informal \"you\" (<strong>ti</strong>) and a formal / plural \"you\" (<strong>ju</strong>). Use <strong>ju</strong> with strangers, older people, officials, and when speaking to several people; use <strong>ti</strong> with friends, family, children and peers. The verb changes too: <strong>Si je?</strong> (informal) vs. <strong>Si jeni?</strong> (formal / plural).",
            examples: [
              { t: "Si je?", en: "How are you? (informal)" },
              { t: "Si jeni?", en: "How are you? (formal or plural)" },
              { t: "Të lutem.", en: "Please. (informal)" },
              { t: "Ju lutem.", en: "Please. (formal or plural)" }
            ]
          },
          vocab: [
            { t: "Përshëndetje", en: "Hello", ipa: "pur-shun-DEH-tyeh", emoji: "👋" },
            { t: "Mirëmëngjes", en: "Good morning", ipa: "MEE-ruh-mun-JEHS", emoji: "🌅" },
            { t: "Mirëdita", en: "Good day / Hello", ipa: "mee-ruh-DEE-tah", emoji: "🌤️" },
            { t: "Mirëmbrëma", en: "Good evening", ipa: "mee-ruh-MBRUH-mah", emoji: "🌆" },
            { t: "Natën e mirë", en: "Good night", ipa: "NAH-tun eh MEE-ruh", emoji: "🌙" },
            { t: "Mirupafshim", en: "Goodbye", ipa: "mee-roo-pahf-SHEEM", emoji: "👋" },
            { t: "Faleminderit", en: "Thank you", ipa: "fah-leh-meen-DEH-reet", emoji: "😊" },
            { t: "Të lutem", en: "Please (informal)", ipa: "tuh LOO-tehm", emoji: "🙏" },
            { t: "Ju lutem", en: "Please (formal)", ipa: "yoo LOO-tehm", emoji: "🙏" },
            { t: "Më falni", en: "Excuse me / Sorry (formal)", ipa: "muh FAHL-nee", emoji: "🙇" },
            { t: "Si je?", en: "How are you? (informal)", ipa: "see yeh", emoji: "🤔" },
            { t: "Jam mirë", en: "I am fine", ipa: "yahm MEE-ruh", emoji: "😊" }
          ],
          phrases: [
            { t: "Përshëndetje! Si je?", en: "Hi! How are you?" },
            { t: "Mirë, faleminderit. Po ti?", en: "Fine, thank you. And you?" },
            { t: "Mirupafshim!", en: "Goodbye!" }
          ],
          dialogue: [
            { speaker: "Ana", t: "Mirëdita! Unë jam Ana.", en: "Hello! I am Ana." },
            { speaker: "Ti", t: "Përshëndetje Ana! Unë quhem ___.", en: "Hi Ana! My name is ___." },
            { speaker: "Ana", t: "Gëzohem që u njohëm!", en: "Nice to meet you!" }
          ]
        },
        { id: "0.3", title: "Numbers & First Phrases", icon: "🔢",
          grammar: {
            title: "Introducing yourself: jam & quhem",
            explanation: "Two verbs do almost all the work in introductions. <strong>jam</strong> (to be): <strong>unë jam</strong> (I am), <strong>ti je</strong> (you are), <strong>ai / ajo është</strong> (he / she is). <strong>quhem</strong> (to be called): <strong>unë quhem</strong> (I am called), <strong>ti quhesh</strong>, <strong>ai quhet</strong>. The pronoun <strong>unë</strong> is usually dropped: the verb ending already shows the person. Word order is flexible but usually Subject–Verb, like English.",
            examples: [
              { t: "Unë jam Marko.", en: "I am Marko." },
              { t: "Si quhesh?", en: "What is your name? (informal)" },
              { t: "Jam nga Tirana.", en: "I am from Tirana." }
            ]
          },
          vocab: [
            { t: "zero", en: "zero", ipa: "ZEH-roh", emoji: "0️⃣" },
            { t: "një", en: "one", ipa: "nyuh", emoji: "1️⃣" },
            { t: "dy", en: "two", ipa: "dew", emoji: "2️⃣" },
            { t: "tre", en: "three", ipa: "treh", emoji: "3️⃣" },
            { t: "katër", en: "four", ipa: "KAH-tur", emoji: "4️⃣" },
            { t: "pesë", en: "five", ipa: "PEH-suh", emoji: "5️⃣" },
            { t: "gjashtë", en: "six", ipa: "JAHSH-tuh", emoji: "6️⃣" },
            { t: "shtatë", en: "seven", ipa: "SHTAH-tuh", emoji: "7️⃣" },
            { t: "tetë", en: "eight", ipa: "TEH-tuh", emoji: "8️⃣" },
            { t: "nëntë", en: "nine", ipa: "NUN-tuh", emoji: "9️⃣" },
            { t: "dhjetë", en: "ten", ipa: "DHYEH-tuh", emoji: "🔟" },
            { t: "Unë quhem", en: "My name is", ipa: "OO-nuh KOO-hem" },
            { t: "Unë jam", en: "I am", ipa: "OO-nuh yahm" },
            { t: "Jam nga", en: "I am from", ipa: "yahm ngah" }
          ],
          phrases: [
            { t: "Quhem Luli dhe jam nga Tirana.", en: "My name is Luli and I am from Tirana." },
            { t: "Sa vjeç je?", en: "How old are you?" },
            { t: "Jam njëzet vjeç.", en: "I am twenty years old." }
          ]
        }
      ]
    },

    // ============================== LEVEL 1 ==============================
    { id: 1, title: "Level 1 · Beginner I", cefr: "A1",
      subtitle: "Nouns, simple verbs, and everyday people", color: "#D6336C",
      units: [
        { id: "1.1", title: "Nouns, Gender & Definite Endings", icon: "📦",
          grammar: {
            title: "The article sits at the end of the noun",
            explanation: "Albanian has no separate word for \"the\". Instead the definite article is a <strong>suffix</strong>. Nouns are masculine, feminine or neuter. Most masculine nouns add <strong>-i</strong> (or <strong>-u</strong>) and most feminine nouns add <strong>-a</strong> (or <strong>-ja</strong> after a vowel): <strong>libër → libri</strong>, <strong>djalë → djali</strong>, <strong>shtëpi → shtëpia</strong>, <strong>vajzë → vajza</strong>. \"A / an\" is the separate word <strong>një</strong>. Plural definite endings are usually <strong>-t / -të</strong>: <strong>librat, shtëpitë, vajzat</strong>.",
            examples: [
              { t: "një libër → libri", en: "a book → the book" },
              { t: "një shtëpi → shtëpia", en: "a house → the house" },
              { t: "një vajzë → vajza", en: "a girl → the girl" },
              { t: "një qen → qeni", en: "a dog → the dog" },
              { t: "librat", en: "the books" }
            ]
          },
          vocab: [
            { t: "libër", en: "book (the book: libri)", ipa: "LEE-bur", emoji: "📖" },
            { t: "shtëpi", en: "house (the house: shtëpia)", ipa: "shtuh-PEE", emoji: "🏠" },
            { t: "tavolinë", en: "table (the table: tavolina)", ipa: "tah-voh-LEE-nuh", emoji: "🍽️" },
            { t: "karrige", en: "chair (the chair: karrigia)", ipa: "kah-REE-gyeh", emoji: "🪑" },
            { t: "derë", en: "door (the door: dera)", ipa: "DEH-ruh", emoji: "🚪" },
            { t: "dritare", en: "window (the window: dritarja)", ipa: "dree-TAH-reh", emoji: "🪟" },
            { t: "qen", en: "dog (the dog: qeni)", ipa: "chen", emoji: "🐕" },
            { t: "mace", en: "cat (the cat: macja)", ipa: "MAH-tseh", emoji: "🐱" },
            { t: "çantë", en: "bag (the bag: çanta)", ipa: "CHAHN-tuh", emoji: "👜" },
            { t: "telefon", en: "phone (the phone: telefoni)", ipa: "teh-leh-FOHN", emoji: "📱" },
            { t: "makinë", en: "car (the car: makina)", ipa: "mah-KEE-nuh", emoji: "🚗" },
            { t: "djalë", en: "boy (the boy: djali)", ipa: "DYAH-luh", emoji: "👦" },
            { t: "vajzë", en: "girl (the girl: vajza)", ipa: "VAHY-zuh", emoji: "👧" },
            { t: "mik", en: "friend / guest (the friend: miku)", ipa: "meek" }
          ],
          phrases: [
            { t: "Ky është një libër.", en: "This is a book." },
            { t: "Libri është mbi tavolinë.", en: "The book is on the table." },
            { t: "Qeni është në shtëpi.", en: "The dog is at home." }
          ]
        },
        { id: "1.2", title: "Jam, Kam & States", icon: "🧩",
          grammar: {
            title: "To be (jam) and to have (kam)",
            explanation: "<strong>jam</strong> (be): jam, je, është, jemi, jeni, janë. <strong>kam</strong> (have): kam, ke, ka, kemi, keni, kanë. Many feelings that English says with \"to be\" are said with <strong>kam</strong> + a noun in Albanian: <strong>kam uri</strong> (lit. \"I have hunger\" = I'm hungry), <strong>kam etje</strong> (I'm thirsty). For tiredness or mood, use <strong>jam</strong> with an adjective that agrees: <strong>i lodhur</strong> (m.) / <strong>e lodhur</strong> (f.). Negation puts <strong>nuk</strong> before the verb: <strong>nuk kam</strong>, <strong>nuk jam</strong>.",
            examples: [
              { t: "Kam uri.", en: "I am hungry." },
              { t: "Ti je i lodhur.", en: "You are tired. (to a man)" },
              { t: "Ajo është e lumtur.", en: "She is happy." },
              { t: "Nuk kam kohë.", en: "I don't have time." }
            ]
          },
          vocab: [
            { t: "jam", en: "I am", ipa: "yahm" },
            { t: "je", en: "you are", ipa: "yeh" },
            { t: "është", en: "he / she / it is", ipa: "UHSHT" },
            { t: "kam", en: "I have", ipa: "kahm" },
            { t: "ke", en: "you have", ipa: "keh" },
            { t: "ka", en: "he / she has", ipa: "kah" },
            { t: "kam uri", en: "I am hungry", ipa: "kahm oo-REE", emoji: "🍽️" },
            { t: "kam etje", en: "I am thirsty", ipa: "kahm EH-tyeh", emoji: "🥤" },
            { t: "kam gjumë", en: "I am sleepy", ipa: "kahm JOO-muh", emoji: "😴" },
            { t: "kam frikë", en: "I am afraid", ipa: "kahm FREE-kuh", emoji: "😨" },
            { t: "jam i lodhur", en: "I am tired (a man says)", ipa: "yahm ee LOH-dhoor", emoji: "😩" },
            { t: "jam e lodhur", en: "I am tired (a woman says)", ipa: "yahm eh LOH-dhoor", emoji: "😩" },
            { t: "jam i lumtur", en: "I am happy (a man says)", ipa: "yahm ee LOOM-toor", emoji: "😄" },
            { t: "jam e lumtur", en: "I am happy (a woman says)", ipa: "yahm eh LOOM-toor", emoji: "😄" }
          ],
          phrases: [
            { t: "Kam një pyetje.", en: "I have a question." },
            { t: "Nuk kam kohë sot.", en: "I don't have time today." },
            { t: "Unë jam student.", en: "I am a student. (a man says)" }
          ],
          dialogue: [
            { speaker: "Gent", t: "Përshëndetje! Si je?", en: "Hi! How are you?" },
            { speaker: "Ti", t: "Jam mirë, por kam uri. Po ti?", en: "I'm fine, but I'm hungry. And you?" },
            { speaker: "Gent", t: "Unë jam i lodhur.", en: "I'm tired." }
          ]
        },
        { id: "1.3", title: "Family & the Present Tense", icon: "👨‍👩‍👧",
          grammar: {
            title: "Present tense of verbs in -oj",
            explanation: "Many verbs end in <strong>-oj</strong>. Take <strong>punoj</strong> (I work): <strong>punoj, punon, punon, punojmë, punoni, punojnë</strong>. The ending shows who is acting, so <strong>unë / ti / ai</strong> are usually left out. Possessives come <strong>after</strong> the noun and agree with it: <strong>nëna ime</strong> (my mother), <strong>babai im</strong> (my father), <strong>vëllai im</strong> (my brother), <strong>motra ime</strong> (my sister).",
            examples: [
              { t: "Unë punoj në bankë.", en: "I work at a bank." },
              { t: "Nëna ime punon në spital.", en: "My mother works at a hospital." },
              { t: "Babai im jeton në Tiranë.", en: "My father lives in Tirana." }
            ]
          },
          vocab: [
            { t: "familje", en: "family", ipa: "fah-MEE-lyeh", emoji: "👨‍👩‍👧" },
            { t: "nënë", en: "mother", ipa: "NUH-nuh", emoji: "👩" },
            { t: "baba", en: "father", ipa: "BAH-bah", emoji: "👨" },
            { t: "vëlla", en: "brother", ipa: "vuh-LAH", emoji: "👦" },
            { t: "motër", en: "sister", ipa: "MOH-tur", emoji: "👧" },
            { t: "gjysh", en: "grandfather", ipa: "jyoosh", emoji: "👴" },
            { t: "gjyshe", en: "grandmother", ipa: "JYOO-sheh", emoji: "👵" },
            { t: "burrë", en: "husband / man", ipa: "BOO-ruh", emoji: "🧔" },
            { t: "grua", en: "wife / woman", ipa: "GROO-ah", emoji: "👩" },
            { t: "fëmijë", en: "child", ipa: "fuh-MEE-yuh", emoji: "🧒" },
            { t: "xhaxha", en: "uncle (father's brother)", ipa: "JAH-jah" },
            { t: "dajë", en: "uncle (mother's brother)", ipa: "DAH-yuh" },
            { t: "teze", en: "aunt (mother's sister)", ipa: "TEH-zeh" },
            { t: "hallë", en: "aunt (father's sister)", ipa: "HAH-luh" }
          ],
          phrases: [
            { t: "Kam një vëlla dhe një motër.", en: "I have a brother and a sister." },
            { t: "Nëna ime punon në spital.", en: "My mother works at a hospital." },
            { t: "Familja ime është e madhe.", en: "My family is big." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Ke vëllezër a motra?", en: "Do you have brothers or sisters?" },
            { speaker: "Ti", t: "Po, kam një motër. Ajo quhet ___.", en: "Yes, I have a sister. Her name is ___." },
            { speaker: "Ana", t: "Çfarë pune bën ajo?", en: "What does she do for work?" }
          ]
        }
      ]
    },

    // ============================== LEVEL 2 ==============================
    { id: 2, title: "Level 2 · Beginner II", cefr: "A1+",
      subtitle: "Objects, food, and describing things", color: "#C2255C",
      units: [
        { id: "2.1", title: "The Accusative & Food", icon: "🎯",
          grammar: {
            title: "Definite objects take the accusative",
            explanation: "When the object of a verb is <strong>definite</strong> (\"the bread\", \"the coffee\"), it takes the accusative ending: masculine <strong>-in / -un</strong> (<strong>libri → librin</strong>, <strong>shoku → shokun</strong>), feminine <strong>-n</strong> added to the definite form (<strong>buka → bukën</strong>, <strong>kafeja → kafenë</strong>, <strong>shtëpia → shtëpinë</strong>). Indefinite objects look just like the basic noun: <strong>ha bukë</strong> (I eat bread), <strong>pi çaj</strong> (I drink tea). Useful verbs: <strong>ha</strong> (eat), <strong>pi</strong> (drink).",
            examples: [
              { t: "Unë ha bukë.", en: "I eat bread." },
              { t: "Unë e ha bukën.", en: "I eat the bread." },
              { t: "Ajo pi kafenë.", en: "She drinks the coffee." },
              { t: "Lexoj librin.", en: "I read the book." }
            ]
          },
          vocab: [
            { t: "bukë", en: "bread", ipa: "BOO-kuh", emoji: "🍞" },
            { t: "ujë", en: "water", ipa: "OO-yuh", emoji: "💧" },
            { t: "kafe", en: "coffee", ipa: "kah-FEH", emoji: "☕" },
            { t: "çaj", en: "tea", ipa: "chahy", emoji: "🍵" },
            { t: "qumësht", en: "milk", ipa: "KOO-muhsht", emoji: "🥛" },
            { t: "mish", en: "meat", ipa: "meesh", emoji: "🥩" },
            { t: "peshk", en: "fish", ipa: "pehshk", emoji: "🐟" },
            { t: "djathë", en: "cheese", ipa: "DYAH-thuh", emoji: "🧀" },
            { t: "vezë", en: "egg", ipa: "VEH-zuh", emoji: "🥚" },
            { t: "sallatë", en: "salad", ipa: "sah-LAH-tuh", emoji: "🥗" },
            { t: "supë", en: "soup", ipa: "SOO-puh", emoji: "🍲" },
            { t: "mollë", en: "apple", ipa: "MOH-luh", emoji: "🍎" },
            { t: "ha", en: "I eat", ipa: "hah", emoji: "🍽️" },
            { t: "pi", en: "I drink", ipa: "pee", emoji: "🥤" }
          ],
          phrases: [
            { t: "Unë ha mollë dhe pi çaj.", en: "I eat an apple and drink tea." },
            { t: "Çfarë ha në mëngjes?", en: "What do you eat in the morning?" },
            { t: "Më pëlqen kafeja.", en: "I like coffee." }
          ]
        },
        { id: "2.2", title: "Ordering & Prices", icon: "🍽️",
          grammar: {
            title: "This & that: ky, kjo, ai, ajo",
            explanation: "Demonstratives agree with gender: <strong>ky</strong> (this, masculine), <strong>kjo</strong> (this, feminine), <strong>ai</strong> (that, masculine), <strong>ajo</strong> (that, feminine). They go before an indefinite noun: <strong>ky libër</strong>, <strong>kjo kafe</strong>. To ask about price: <strong>Sa kushton?</strong> (how much does it cost). Remember round numbers: <strong>njëzet</strong> (20), <strong>tridhjetë</strong> (30), <strong>dyzet</strong> (40), <strong>pesëdhjetë</strong> (50), <strong>njëqind</strong> (100).",
            examples: [
              { t: "Ky libër kushton dhjetë euro.", en: "This book costs ten euros." },
              { t: "Kjo kafe është e mirë.", en: "This coffee is good." },
              { t: "Sa kushton kjo?", en: "How much does this cost?" }
            ]
          },
          vocab: [
            { t: "njëzet", en: "twenty", ipa: "NYUH-zet" },
            { t: "tridhjetë", en: "thirty", ipa: "tree-DHYEH-tuh" },
            { t: "dyzet", en: "forty", ipa: "DEW-zet" },
            { t: "pesëdhjetë", en: "fifty", ipa: "peh-suh-DHYEH-tuh" },
            { t: "njëqind", en: "one hundred", ipa: "nyuh-CHEEND" },
            { t: "menu", en: "menu", ipa: "meh-NOO", emoji: "📋" },
            { t: "kamarier", en: "waiter", ipa: "kah-mah-ree-EHR", emoji: "🤵" },
            { t: "llogari", en: "bill", ipa: "lloh-gah-REE", emoji: "🧾" },
            { t: "çmim", en: "price", ipa: "chmeem" },
            { t: "euro", en: "euro", ipa: "EH-oo-roh", emoji: "💶" },
            { t: "lekë", en: "lek (Albanian currency)", ipa: "LEH-kuh", emoji: "💰" },
            { t: "me", en: "with", ipa: "meh" },
            { t: "pa", en: "without", ipa: "pah" }
          ],
          phrases: [
            { t: "Një kafe, ju lutem.", en: "A coffee, please." },
            { t: "Llogarinë, ju lutem.", en: "The bill, please." },
            { t: "Sa kushton kjo?", en: "How much does this cost?" }
          ],
          dialogue: [
            { speaker: "Kamarieri", t: "Mirëdita! Çfarë dëshironi?", en: "Good day! What would you like?" },
            { speaker: "Ti", t: "Një kafe dhe një ujë, ju lutem.", en: "A coffee and a water, please." },
            { speaker: "Kamarieri", t: "Menjëherë.", en: "Right away." }
          ]
        },
        { id: "2.3", title: "Colors & Adjectives", icon: "🎨",
          grammar: {
            title: "Adjectives follow the noun and take a linking article",
            explanation: "Most adjectives come <strong>after</strong> the noun and carry a small linking article that matches the noun: <strong>i</strong> (masculine singular), <strong>e</strong> (feminine singular), <strong>të</strong> (plural). Feminine adjectives often end in <strong>-e</strong>: <strong>i madh → e madhe</strong>, <strong>i kuq → e kuqe</strong>, <strong>i ri → e re</strong>. A few words like <strong>blu</strong> and <strong>jeshil</strong> do not change.",
            examples: [
              { t: "një libër i ri", en: "a new book" },
              { t: "një shtëpi e re", en: "a new house" },
              { t: "libra të rinj", en: "new books" },
              { t: "makina e kuqe", en: "the red car" }
            ]
          },
          vocab: [
            { t: "i kuq", en: "red (feminine: e kuqe)", ipa: "ee kook", emoji: "🔴" },
            { t: "i verdhë", en: "yellow (feminine: e verdhë)", ipa: "ee VEHR-dhuh", emoji: "🟡" },
            { t: "i bardhë", en: "white (feminine: e bardhë)", ipa: "ee BAHR-dhuh", emoji: "⚪" },
            { t: "i zi", en: "black (feminine: e zezë)", ipa: "ee zee", emoji: "⚫" },
            { t: "jeshil", en: "green", ipa: "yeh-SHEEL", emoji: "🟢" },
            { t: "blu", en: "blue", ipa: "bloo", emoji: "🔵" },
            { t: "i madh", en: "big (feminine: e madhe)", ipa: "ee mahdh" },
            { t: "i vogël", en: "small (feminine: e vogël)", ipa: "ee VOH-gul" },
            { t: "i ri", en: "new / young (feminine: e re)", ipa: "ee ree" },
            { t: "i vjetër", en: "old (feminine: e vjetër)", ipa: "ee VYEH-tur" },
            { t: "i bukur", en: "beautiful (feminine: e bukur)", ipa: "ee BOO-koor" },
            { t: "i mirë", en: "good (feminine: e mirë)", ipa: "ee MEE-ruh" },
            { t: "i shtrenjtë", en: "expensive (feminine: e shtrenjtë)", ipa: "ee SHTREN-tuh" },
            { t: "i lirë", en: "cheap (feminine: e lirë)", ipa: "ee LEE-ruh" }
          ],
          phrases: [
            { t: "Kam një makinë të kuqe.", en: "I have a red car." },
            { t: "Shtëpia jonë është e madhe dhe e bardhë.", en: "Our house is big and white." },
            { t: "Ky çaj është shumë i mirë.", en: "This tea is very good." }
          ]
        }
      ]
    },
    // ============================== LEVEL 3 ==============================
    { id: 3, title: "Level 3 · Elementary", cefr: "A2",
      subtitle: "Possession, wanting and needing, and daily routine", color: "#AE3EC9",
      units: [
        { id: "3.1", title: "Possession & Giving (Genitive and Dative)", icon: "🤝",
          grammar: {
            title: "Whose is it? Genitive and dative",
            explanation: "To say that something belongs to someone, use the noun + a linking article (<strong>i / e</strong>) + the <strong>genitive</strong> form of the owner: <strong>libri i Anës</strong> (Ana's book), <strong>shtëpia e Gentit</strong> (Gent's house), <strong>makina e vëllait</strong> (the brother's car). The same form (for names and definite nouns) is used as the <strong>dative</strong> for the person who receives something: <strong>i jap një libër Anës</strong> (I give Ana a book). A short pronoun (<strong>i</strong>) usually goes before the verb and \"doubles\" the dative noun.",
            examples: [
              { t: "libri i Anës", en: "Ana's book" },
              { t: "shtëpia e Gentit", en: "Gent's house" },
              { t: "makina e vëllait", en: "the brother's car" },
              { t: "I jap një libër Anës.", en: "I give Ana a book." }
            ]
          },
          vocab: [
            { t: "jap", en: "I give", ipa: "yahp" },
            { t: "dërgoj", en: "I send", ipa: "DUR-goy" },
            { t: "tregoj", en: "I tell / show", ipa: "treh-GOY" },
            { t: "blej", en: "I buy", ipa: "blehy" },
            { t: "shes", en: "I sell", ipa: "shehs" },
            { t: "sjell", en: "I bring", ipa: "syehl" },
            { t: "dhuratë", en: "gift", ipa: "dhoo-RAH-tuh", emoji: "🎁" },
            { t: "letër", en: "letter / paper", ipa: "LEH-tur", emoji: "✉️" },
            { t: "mesazh", en: "message", ipa: "meh-SAHZH", emoji: "💬" },
            { t: "shok", en: "friend (male)", ipa: "shohk" },
            { t: "shoqe", en: "friend (female)", ipa: "SHOH-cheh" },
            { t: "komshi", en: "neighbor", ipa: "kohm-SHEE" }
          ],
          phrases: [
            { t: "Libri i kujt është ky?", en: "Whose book is this?" },
            { t: "Është libri i Anës.", en: "It is Ana's book." },
            { t: "I dërgoj një mesazh vëllait.", en: "I send my brother a message." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Çanta e kujt është kjo?", en: "Whose bag is this?" },
            { speaker: "Ti", t: "Është çanta ime. Faleminderit!", en: "It's my bag. Thank you!" },
            { speaker: "Ana", t: "S'ka gjë. Çanta jote është e bukur.", en: "No problem. Your bag is nice." }
          ]
        },
        { id: "3.2", title: "Wanting, Needing & Being Able", icon: "🛠️",
          grammar: {
            title: "dua të, mund të, duhet të",
            explanation: "After <strong>dua</strong> (I want), <strong>mund</strong> (I can) and <strong>duhet</strong> (it is necessary / must), the next verb goes into the subjunctive, introduced by <strong>të</strong>. For most verbs the subjunctive looks like the present: <strong>dua të shkoj</strong> (I want to go), <strong>mund të flas</strong> (I can speak), <strong>duhet të punoj</strong> (I have to work). <strong>dua</strong>: dua, do, do, duam, doni, duan. The same <strong>do të</strong> + verb makes the future: <strong>do të shkoj nesër</strong> (I will go tomorrow). There is no infinitive in standard Albanian.",
            examples: [
              { t: "Dua të flas shqip.", en: "I want to speak Albanian." },
              { t: "Mund të më ndihmosh?", en: "Can you help me?" },
              { t: "Duhet të punoj sot.", en: "I have to work today." },
              { t: "Nesër do të shkoj në treg.", en: "Tomorrow I will go to the market." }
            ]
          },
          vocab: [
            { t: "dua", en: "I want / I love", ipa: "DOO-ah" },
            { t: "mund", en: "I can", ipa: "moond" },
            { t: "duhet", en: "it is necessary / must", ipa: "DOO-heht" },
            { t: "di", en: "I know", ipa: "dee" },
            { t: "flas", en: "I speak", ipa: "flahs" },
            { t: "kuptoj", en: "I understand", ipa: "koop-TOY" },
            { t: "mësoj", en: "I learn / teach", ipa: "muh-SOY" },
            { t: "lexoj", en: "I read", ipa: "leh-DZOY" },
            { t: "shkruaj", en: "I write", ipa: "SHKROO-ahy" },
            { t: "pres", en: "I wait", ipa: "prehs" },
            { t: "shkoj", en: "I go", ipa: "shkoy" },
            { t: "vij", en: "I come", ipa: "veey" },
            { t: "shqip", en: "Albanian (language adverb)", ipa: "shcheep" },
            { t: "anglisht", en: "English (language adverb)", ipa: "ahn-GLEESHT" }
          ],
          phrases: [
            { t: "A flisni anglisht?", en: "Do you speak English?" },
            { t: "Flisni ngadalë, ju lutem.", en: "Speak slowly, please." },
            { t: "Nuk e kuptoj.", en: "I don't understand." }
          ],
          dialogue: [
            { speaker: "Gent", t: "Përshëndetje! Çfarë dëshiron?", en: "Hi! What would you like?" },
            { speaker: "Ti", t: "Dua të mësoj shqip. A mund të më ndihmosh?", en: "I want to learn Albanian. Can you help me?" },
            { speaker: "Gent", t: "Sigurisht! Po flet shumë mirë.", en: "Of course! You speak very well." }
          ]
        },
        { id: "3.3", title: "Time & Daily Routine", icon: "⏰",
          grammar: {
            title: "Telling time and days of the week",
            explanation: "Ask the time with <strong>Sa është ora?</strong>. Answer with <strong>Ora është</strong> + number: <strong>Ora është tetë</strong> (it is eight). Minutes after the hour use <strong>e</strong> (and): <strong>ora tre e dhjetë</strong> (ten past three); minutes before use <strong>pa</strong> (without): <strong>ora katër pa dhjetë</strong> (ten to four). \"Half past\" is <strong>e gjysmë</strong>: <strong>ora dy e gjysmë</strong>. \"At\" a time is <strong>në orën</strong>: <strong>në orën shtatë</strong>. Days of the week are not capitalized and begin with the feminine linking <strong>e</strong>: <strong>e hënë</strong> (Monday).",
            examples: [
              { t: "Sa është ora?", en: "What time is it?" },
              { t: "Ora është dy e gjysmë.", en: "It is half past two." },
              { t: "Në orën tetë.", en: "At eight o'clock." },
              { t: "E hënë, e martë", en: "Monday, Tuesday" }
            ]
          },
          vocab: [
            { t: "e hënë", en: "Monday", ipa: "eh HUH-nuh" },
            { t: "e martë", en: "Tuesday", ipa: "eh MAHR-tuh" },
            { t: "e mërkurë", en: "Wednesday", ipa: "eh muhr-KOO-ruh" },
            { t: "e enjte", en: "Thursday", ipa: "eh EN-teh" },
            { t: "e premte", en: "Friday", ipa: "eh PREHM-teh" },
            { t: "e shtunë", en: "Saturday", ipa: "eh SHTOO-nuh" },
            { t: "e diel", en: "Sunday", ipa: "eh DYEHL" },
            { t: "sot", en: "today", ipa: "soht" },
            { t: "nesër", en: "tomorrow", ipa: "NEH-sur" },
            { t: "dje", en: "yesterday", ipa: "dyeh" },
            { t: "mëngjes", en: "morning", ipa: "mun-JEHS" },
            { t: "mbrëmje", en: "evening", ipa: "MBRUH-myeh" },
            { t: "ora", en: "the hour / clock", ipa: "OH-rah", emoji: "🕐" }
          ],
          phrases: [
            { t: "Sa është ora?", en: "What time is it?" },
            { t: "Çohem në orën shtatë.", en: "I get up at seven." },
            { t: "Të shtunën shkoj në treg.", en: "On Saturday I go to the market." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Kur fillon puna jote?", en: "When does your work start?" },
            { speaker: "Ti", t: "Në orën tetë. Po puna jote?", en: "At eight. And yours?" },
            { speaker: "Ana", t: "Në orën nëntë. Sot kam shumë punë.", en: "At nine. Today I have a lot of work." }
          ]
        }
      ]
    },

    // ============================== LEVEL 4 ==============================
    { id: 4, title: "Level 4 · Pre-Intermediate", cefr: "A2+",
      subtitle: "Talking about the past and getting around", color: "#7048E8",
      units: [
        { id: "4.1", title: "The Perfect Tense (kam bërë)", icon: "🕰️",
          grammar: {
            title: "Perfect = kam + participle",
            explanation: "The perfect tense is made with <strong>kam</strong> (have) + the participle: <strong>kam punuar</strong> (I have worked), <strong>ke lexuar</strong>, <strong>ka shkuar</strong>. Regular participles often end in <strong>-uar</strong> or <strong>-ur</strong>, but many common verbs are irregular: <strong>bëj → bërë</strong>, <strong>shoh → parë</strong>, <strong>them → thënë</strong>, <strong>ha → ngrënë</strong>, <strong>marr → marrë</strong>. In everyday speech the perfect also covers many things English would put in the simple past. The negative is <strong>nuk kam</strong> + participle.",
            examples: [
              { t: "Kam punuar gjithë ditën.", en: "I have worked all day." },
              { t: "Çfarë ke bërë sot?", en: "What have you done today?" },
              { t: "Nuk e kam parë kurrë.", en: "I have never seen it." }
            ]
          },
          vocab: [
            { t: "kam bërë", en: "I have done / made", ipa: "kahm BUH-ruh" },
            { t: "kam parë", en: "I have seen", ipa: "kahm PAH-ruh" },
            { t: "kam thënë", en: "I have said", ipa: "kahm THUH-nuh" },
            { t: "kam ngrënë", en: "I have eaten", ipa: "kahm NGRUH-nuh" },
            { t: "kam pirë", en: "I have drunk", ipa: "kahm PEE-ruh" },
            { t: "kam marrë", en: "I have taken", ipa: "kahm MAH-ruh" },
            { t: "kam dhënë", en: "I have given", ipa: "kahm DHUH-nuh" },
            { t: "kam folur", en: "I have spoken", ipa: "kahm FOH-loor" },
            { t: "kam punuar", en: "I have worked", ipa: "kahm poo-NOO-ahr" },
            { t: "kam lexuar", en: "I have read", ipa: "kahm leh-DZOO-ahr" },
            { t: "kam shkuar", en: "I have gone", ipa: "kahm SHKOO-ahr" },
            { t: "kam ardhur", en: "I have come", ipa: "kahm AHR-dhoor" },
            { t: "kam qenë", en: "I have been", ipa: "kahm CHEH-nuh" },
            { t: "kam pasur", en: "I have had", ipa: "kahm PAH-soor" }
          ],
          phrases: [
            { t: "Çfarë ke bërë sot?", en: "What have you done today?" },
            { t: "Kam punuar gjithë ditën.", en: "I have worked all day." },
            { t: "Ke qenë ndonjëherë në Shqipëri?", en: "Have you ever been to Albania?" }
          ],
          dialogue: [
            { speaker: "Gent", t: "Ke qenë ndonjëherë në Tiranë?", en: "Have you ever been to Tirana?" },
            { speaker: "Ti", t: "Jo, nuk kam qenë kurrë. Po ti?", en: "No, I have never been. And you?" },
            { speaker: "Gent", t: "Po, kam qenë shumë herë.", en: "Yes, I have been many times." }
          ]
        },
        { id: "4.2", title: "Daily Routine & Non-Active Verbs", icon: "🪞",
          grammar: {
            title: "Non-active (reflexive) verbs in -hem / -em",
            explanation: "Albanian has a <strong>non-active</strong> form that covers reflexive actions (washing yourself), reciprocal actions (meeting each other) and some feelings. The present endings are <strong>-em, -esh, -et, -emi, -eni, -en</strong>: <strong>lahem</strong> (I wash myself), <strong>lahesh</strong>, <strong>lahet</strong>, <strong>lahemi</strong>, <strong>laheni</strong>, <strong>lahen</strong>. Many verbs with a <strong>-hem</strong> ending belong here: <strong>kthehem</strong> (I return), <strong>takohem</strong> (I meet), <strong>gëzohem</strong> (I am glad). Note that <strong>quhem</strong> (I am called) is also non-active.",
            examples: [
              { t: "Çohem herët çdo ditë.", en: "I get up early every day." },
              { t: "Takohemi në orën gjashtë.", en: "We meet at six o'clock." },
              { t: "Si ndihesh sot?", en: "How do you feel today?" }
            ]
          },
          vocab: [
            { t: "zgjohem", en: "I wake up", ipa: "ZGYOH-hem" },
            { t: "çohem", en: "I get up", ipa: "CHOH-hem" },
            { t: "lahem", en: "I wash myself", ipa: "LAH-hem" },
            { t: "vishem", en: "I get dressed", ipa: "VEE-shem" },
            { t: "ulem", en: "I sit down", ipa: "OO-lem" },
            { t: "kthehem", en: "I return", ipa: "KTHEH-hem" },
            { t: "takohem", en: "I meet", ipa: "tah-KOH-hem" },
            { t: "gëzohem", en: "I am glad", ipa: "guh-ZOH-hem" },
            { t: "ndihem", en: "I feel", ipa: "ndee-HEM" },
            { t: "herët", en: "early", ipa: "HEH-rut" },
            { t: "vonë", en: "late", ipa: "VOH-nuh" },
            { t: "çdo ditë", en: "every day", ipa: "chdoh DEE-tuh" }
          ],
          phrases: [
            { t: "Zgjohem në orën gjashtë dhe lahem.", en: "I wake up at six and wash." },
            { t: "Kthehem në shtëpi vonë.", en: "I come back home late." },
            { t: "Gëzohem që të shoh.", en: "I am glad to see you." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Në çfarë ore çohesh çdo ditë?", en: "At what time do you get up every day?" },
            { speaker: "Ti", t: "Çohem në orën shtatë. Po ti?", en: "I get up at seven. And you?" },
            { speaker: "Ana", t: "Unë çohem më herët, në gjashtë.", en: "I get up earlier, at six." }
          ]
        },
        { id: "4.3", title: "Places, Directions & Prepositions", icon: "🧭",
          grammar: {
            title: "Prepositions and the case that follows",
            explanation: "In Albanian, prepositions decide the form of the noun. <strong>në</strong> (in / to), <strong>me</strong> (with), <strong>për</strong> (for) take the accusative: <strong>në shkollë</strong>, <strong>me shokun</strong>. <strong>nga</strong> means from: <strong>nga qyteti</strong>. Prepositions of place like <strong>pas</strong> (behind / after), <strong>para</strong> (in front of / before), <strong>afër</strong> (near) and <strong>larg</strong> (far from) take the genitive-dative form of a definite noun: <strong>pas stacionit</strong>, <strong>afër parkut</strong>, <strong>larg shtëpisë</strong>.",
            examples: [
              { t: "Shkoj në shkollë.", en: "I go to school." },
              { t: "Banka është pas stacionit.", en: "The bank is behind the station." },
              { t: "Farmacia është afër parkut.", en: "The pharmacy is near the park." }
            ]
          },
          vocab: [
            { t: "qytet", en: "city / town", ipa: "chew-TEHT", emoji: "🏙️" },
            { t: "shkollë", en: "school", ipa: "SHKOH-luh", emoji: "🏫" },
            { t: "spital", en: "hospital", ipa: "spee-TAHL", emoji: "🏥" },
            { t: "bankë", en: "bank", ipa: "BAHN-kuh", emoji: "🏦" },
            { t: "dyqan", en: "shop", ipa: "dew-CHAHN", emoji: "🏪" },
            { t: "stacion", en: "station", ipa: "stah-tsee-OHN", emoji: "🚉" },
            { t: "aeroport", en: "airport", ipa: "ah-eh-roh-POHRT", emoji: "✈️" },
            { t: "park", en: "park", ipa: "pahrk", emoji: "🌳" },
            { t: "farmaci", en: "pharmacy", ipa: "fahr-mah-TSEE", emoji: "💊" },
            { t: "treg", en: "market", ipa: "treg", emoji: "🛒" },
            { t: "djathtas", en: "right / to the right", ipa: "DYAHTH-tahs" },
            { t: "majtas", en: "left / to the left", ipa: "MAHY-tahs" },
            { t: "drejt", en: "straight ahead", ipa: "dreht" }
          ],
          phrases: [
            { t: "Më falni, ku është stacioni?", en: "Excuse me, where is the station?" },
            { t: "Shkoni drejt dhe pastaj djathtas.", en: "Go straight and then right." },
            { t: "Vij nga Shqipëria.", en: "I come from Albania." }
          ],
          dialogue: [
            { speaker: "Ti", t: "Më falni, ku është banka?", en: "Excuse me, where is the bank?" },
            { speaker: "Kalimtari", t: "Banka është pas stacionit.", en: "The bank is behind the station." },
            { speaker: "Ti", t: "Faleminderit shumë!", en: "Thank you very much!" }
          ]
        }
      ]
    },

    // ============================== LEVEL 5 ==============================
    { id: 5, title: "Level 5 · Intermediate I", cefr: "B1",
      subtitle: "Telling stories and connecting ideas", color: "#4263EB",
      units: [
        { id: "5.1", title: "The Imperfect: Memories & Habits", icon: "📖",
          grammar: {
            title: "Imperfect (e pakryer) for what used to happen",
            explanation: "The <strong>imperfect</strong> describes habits, ongoing situations and backgrounds in the past: <strong>punoja</strong> (I used to work / I was working), <strong>jetoja</strong> (I used to live). Endings for <strong>-oj</strong> verbs: <strong>-oja, -oje, -onte, -onim, -onit, -onin</strong>. Two key irregular verbs: <strong>isha, ishe, ishte, ishim, ishit, ishin</strong> (was / were) and <strong>kisha, kishe, kishte, kishim, kishit, kishin</strong> (had).",
            examples: [
              { t: "Kur isha i vogël, jetoja në fshat.", en: "When I was little, I lived in a village." },
              { t: "Dikur nuk kishte internet.", en: "There used to be no internet." },
              { t: "Çdo verë shkonim te gjyshja.", en: "Every summer we went to grandma's." }
            ]
          },
          vocab: [
            { t: "fëmijëri", en: "childhood", ipa: "fuh-mee-yuh-REE" },
            { t: "kujtim", en: "memory", ipa: "kooy-TEEM" },
            { t: "fshat", en: "village", ipa: "fshaht", emoji: "🏡" },
            { t: "vit", en: "year", ipa: "veet" },
            { t: "dikur", en: "once / formerly", ipa: "DEE-koor" },
            { t: "zakonisht", en: "usually", ipa: "zah-koh-NEESHT" },
            { t: "shpesh", en: "often", ipa: "shpehsh" },
            { t: "gjithmonë", en: "always", ipa: "jeeth-MOH-nuh" },
            { t: "kurrë", en: "never / ever", ipa: "KOO-ruh" },
            { t: "ndonjëherë", en: "sometimes / ever", ipa: "ndoh-nyuh-HEH-ruh" },
            { t: "luaj", en: "I play", ipa: "LOO-ahy" },
            { t: "mbaj mend", en: "I remember", ipa: "mbahy mend" },
            { t: "isha", en: "I was", ipa: "EE-shah" },
            { t: "kisha", en: "I had", ipa: "KEE-shah" }
          ],
          phrases: [
            { t: "Kur isha i vogël, jetoja në fshat.", en: "When I was little, I lived in a village." },
            { t: "Çdo verë shkonim te gjyshja.", en: "Every summer we went to grandma's." },
            { t: "Dikur nuk kishte internet.", en: "There used to be no internet." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Ku jetoje kur ishe i vogël?", en: "Where did you live when you were little?" },
            { speaker: "Ti", t: "Jetoja në një fshat të vogël me gjyshen.", en: "I lived in a small village with my grandmother." },
            { speaker: "Ana", t: "Sa bukur! Luaje shumë jashtë?", en: "How nice! Did you play outside a lot?" }
          ]
        },
        { id: "5.2", title: "The Aorist: Telling a Story", icon: "📚",
          grammar: {
            title: "Aorist (e kryer e thjeshtë) for completed events",
            explanation: "The <strong>aorist</strong> is the narrative past for finished events: <strong>shkova</strong> (I went), <strong>pashë</strong> (I saw), <strong>bëra</strong> (I did). Regular <strong>-oj</strong> verbs: <strong>punova, punove, punoi, punuam, punuat, punuan</strong>. Many verbs are irregular and must be learned: <strong>hëngra</strong> (I ate), <strong>piva</strong> (I drank), <strong>erdha</strong> (I came), <strong>thashë</strong> (I said), <strong>mora</strong> (I took), <strong>dhashë</strong> (I gave). A common story pattern: imperfect for the scene, aorist for the events. Non-active aorist uses <strong>u</strong>: <strong>u ktheva</strong> (I returned).",
            examples: [
              { t: "Dje shkova në treg dhe bleva bukë.", en: "Yesterday I went to the market and bought bread." },
              { t: "Pashë një film të bukur.", en: "I saw a beautiful film." },
              { t: "Pastaj u ktheva në shtëpi.", en: "Then I returned home." }
            ]
          },
          vocab: [
            { t: "shkova", en: "I went", ipa: "SHKOH-vah" },
            { t: "pashë", en: "I saw", ipa: "PAH-shuh" },
            { t: "bëra", en: "I did / made", ipa: "BUH-rah" },
            { t: "hëngra", en: "I ate", ipa: "HUN-grah" },
            { t: "piva", en: "I drank", ipa: "PEE-vah" },
            { t: "erdha", en: "I came", ipa: "EHR-dhah" },
            { t: "thashë", en: "I said", ipa: "THAH-shuh" },
            { t: "mora", en: "I took", ipa: "MOH-rah" },
            { t: "dhashë", en: "I gave", ipa: "DHAH-shuh" },
            { t: "fola", en: "I spoke", ipa: "FOH-lah" },
            { t: "pastaj", en: "then / afterwards", ipa: "PAHS-tahy" },
            { t: "atëherë", en: "then / at that time", ipa: "ah-tuh-HEH-ruh" },
            { t: "papritmas", en: "suddenly", ipa: "pah-PREET-mahs" },
            { t: "më në fund", en: "finally", ipa: "muh nuh foond" }
          ],
          phrases: [
            { t: "Dje shkova në treg dhe bleva bukë.", en: "Yesterday I went to the market and bought bread." },
            { t: "Papritmas dëgjova një zë.", en: "Suddenly I heard a voice." },
            { t: "Më në fund erdha në shtëpi.", en: "Finally I got home." }
          ],
          dialogue: [
            { speaker: "Gent", t: "Çfarë bëre të shtunën?", en: "What did you do on Saturday?" },
            { speaker: "Ti", t: "Shkova në treg, pastaj piva një kafe me shokët.", en: "I went to the market, then had a coffee with my friends." },
            { speaker: "Gent", t: "Sa mirë! Unë punova gjithë ditën.", en: "How nice! I worked all day." }
          ]
        },
        { id: "5.3", title: "Because, If, & Comparing", icon: "📏",
          grammar: {
            title: "Linking clauses and comparing things",
            explanation: "Common connectors: <strong>sepse</strong> (because), <strong>që</strong> (that), <strong>nëse</strong> (if), <strong>kur</strong> (when), <strong>megjithëse</strong> (although), <strong>ndërsa</strong> (while / whereas). To compare, put <strong>më</strong> before the adjective and use <strong>se</strong> for \"than\": <strong>më e madhe se</strong> (bigger than). The superlative adds the article again: <strong>më i madhi</strong> (the biggest). \"As ... as\" is <strong>po aq ... sa</strong>.",
            examples: [
              { t: "Jam i lodhur sepse punova shumë.", en: "I am tired because I worked a lot." },
              { t: "Tirana është më e madhe se Durrësi.", en: "Tirana is bigger than Durrës." },
              { t: "Ai është po aq i gjatë sa unë.", en: "He is as tall as I am." },
              { t: "Mendoj se ke të drejtë.", en: "I think you are right." }
            ]
          },
          vocab: [
            { t: "sepse", en: "because", ipa: "SEH-pseh" },
            { t: "nëse", en: "if", ipa: "NUH-seh" },
            { t: "megjithëse", en: "although", ipa: "meh-jeeth-UH-seh" },
            { t: "ndërsa", en: "while / whereas", ipa: "NDUR-sah" },
            { t: "prandaj", en: "therefore", ipa: "prahn-DAHY" },
            { t: "megjithatë", en: "however", ipa: "meh-jeeth-AH-tuh" },
            { t: "më shumë", en: "more", ipa: "muh SHOO-muh" },
            { t: "më pak", en: "less", ipa: "muh pahk" },
            { t: "më mirë", en: "better", ipa: "muh MEE-ruh" },
            { t: "më keq", en: "worse", ipa: "muh kehch" },
            { t: "po aq", en: "just as", ipa: "poh ahch" },
            { t: "mendoj se", en: "I think that", ipa: "men-DOY seh" }
          ],
          phrases: [
            { t: "Nuk dola sepse binte shi.", en: "I didn't go out because it was raining." },
            { t: "Kjo shtëpi është më e vogël se ajo.", en: "This house is smaller than that one." },
            { t: "Nëse ke kohë, eja.", en: "If you have time, come." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Pse nuk erdhe dje?", en: "Why didn't you come yesterday?" },
            { speaker: "Ti", t: "Nuk erdha sepse isha i lodhur.", en: "I didn't come because I was tired." },
            { speaker: "Ana", t: "Mirë, nëse ke kohë nesër, eja!", en: "OK, if you have time tomorrow, come!" }
          ]
        }
      ]
    },
    // ============================== LEVEL 6 ==============================
    { id: 6, title: "Level 6 · Intermediate II", cefr: "B1+",
      subtitle: "Wishes, hypotheticals, passives and relative clauses", color: "#1C7ED6",
      units: [
        { id: "6.1", title: "The Subjunctive: Hopes, Wishes & Advice", icon: "🌠",
          grammar: {
            title: "Subjunctive with të",
            explanation: "The <strong>subjunctive</strong> (<strong>lidhore</strong>) expresses wishes, hopes, requests and necessity. It is introduced by <strong>të</strong> (or <strong>që të</strong> when the subject changes): <strong>Shpresoj të vish nesër</strong> (I hope you come tomorrow), <strong>Dua që të vish me ne</strong> (I want you to come with us), <strong>Të lutem të më ndihmosh</strong> (Please help me). With object pronouns, they come between <strong>të</strong> and the verb: <strong>të më ndihmosh</strong>. Useful expression: <strong>më duhet të</strong> (I need to).",
            examples: [
              { t: "Shpresoj të vish nesër.", en: "I hope you come tomorrow." },
              { t: "Dua që të vish me ne.", en: "I want you to come with us." },
              { t: "Të lutem të më ndihmosh.", en: "Please help me." },
              { t: "Më duhet të punoj.", en: "I need to work." }
            ]
          },
          vocab: [
            { t: "shpresoj", en: "I hope", ipa: "shpreh-SOY" },
            { t: "dëshiroj", en: "I wish / desire", ipa: "duh-shee-ROY" },
            { t: "propozoj", en: "I propose / suggest", ipa: "proh-poh-ZOY" },
            { t: "këshilloj", en: "I advise", ipa: "kuh-shee-LLOY" },
            { t: "lejoj", en: "I allow", ipa: "leh-YOY" },
            { t: "kërkoj", en: "I ask for / look for", ipa: "kuhr-KOY" },
            { t: "ndoshta", en: "perhaps", ipa: "NDOHSH-tah" },
            { t: "nevojë", en: "need", ipa: "neh-VOH-yuh" },
            { t: "mundësi", en: "possibility / chance", ipa: "moon-duh-SEE" },
            { t: "më duhet", en: "I need", ipa: "muh DOO-heht" },
            { t: "që të", en: "so that", ipa: "chuh tuh" },
            { t: "për të", en: "in order to", ipa: "pur tuh" }
          ],
          phrases: [
            { t: "Shpresoj të vish nesër.", en: "I hope you come tomorrow." },
            { t: "Të lutem të më ndihmosh.", en: "Please help me." },
            { t: "Të këshilloj të flesh më herët.", en: "I advise you to sleep earlier." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Dua që të vish me ne në det.", en: "I want you to come with us to the sea." },
            { speaker: "Ti", t: "Shumë mirë, por më duhet të punoj të shtunën.", en: "Great, but I need to work on Saturday." },
            { speaker: "Ana", t: "Atëherë ndoshta të dielën?", en: "Then maybe on Sunday?" }
          ]
        },
        { id: "6.2", title: "Conditionals & Polite Wishes", icon: "💭",
          grammar: {
            title: "do të + imperfect, and po të",
            explanation: "A real condition uses <strong>nëse</strong> + present: <strong>Nëse bie shi, do të rri në shtëpi</strong> (If it rains, I will stay home). An unreal or hypothetical condition uses <strong>po të</strong> (or <strong>sikur të</strong>) + imperfect, and <strong>do të</strong> + imperfect in the result: <strong>Po të kisha kohë, do të vija</strong> (If I had time, I would come). The same <strong>do të</strong> + imperfect gives polite wishes: <strong>Do të doja një kafe</strong> (I would like a coffee).",
            examples: [
              { t: "Nëse bie shi, do të rri në shtëpi.", en: "If it rains, I will stay at home." },
              { t: "Po të kisha kohë, do të vija.", en: "If I had time, I would come." },
              { t: "Do të doja një kafe, ju lutem.", en: "I would like a coffee, please." }
            ]
          },
          vocab: [
            { t: "po të", en: "if (hypothetical)", ipa: "poh tuh" },
            { t: "sikur", en: "if only / as if", ipa: "SEE-koor" },
            { t: "në rast se", en: "in case", ipa: "nuh rahst seh" },
            { t: "ndryshe", en: "otherwise / differently", ipa: "NDREW-sheh" },
            { t: "do të doja", en: "I would like", ipa: "doh tuh DOH-yah" },
            { t: "do të ishte mirë", en: "it would be good", ipa: "doh tuh EESH-teh MEE-ruh" },
            { t: "udhëtim", en: "trip / journey", ipa: "oo-dhuh-TEEM", emoji: "🧳" },
            { t: "ëndërr", en: "dream", ipa: "UN-dur", emoji: "💭" },
            { t: "rri", en: "I stay / sit", ipa: "rree" },
            { t: "bie shi", en: "it rains", ipa: "BEE-eh shee", emoji: "🌧️" },
            { t: "fitoj", en: "I win", ipa: "fee-TOY", emoji: "🏆" }
          ],
          phrases: [
            { t: "Po të kisha kohë, do të vija.", en: "If I had time, I would come." },
            { t: "Do të doja një kafe, ju lutem.", en: "I would like a coffee, please." },
            { t: "Nëse bie shi, do të rri në shtëpi.", en: "If it rains, I will stay at home." }
          ],
          dialogue: [
            { speaker: "Gent", t: "Çfarë do të bënit po të fitonit shumë para?", en: "What would you do if you won a lot of money?" },
            { speaker: "Ti", t: "Do të udhëtoja nëpër botë.", en: "I would travel around the world." },
            { speaker: "Gent", t: "Do të ishte shumë bukur!", en: "That would be wonderful!" }
          ]
        },
        { id: "6.3", title: "Passives & Relative Clauses", icon: "🧵",
          grammar: {
            title: "Non-active passive and relative clauses with që",
            explanation: "The non-active form also works as a <strong>passive</strong>: the particle <strong>u</strong> + the verb. In the aorist: <strong>u ndërtua</strong> (it was built), <strong>u hap</strong> (it opened / was opened), <strong>u botua</strong> (it was published). The agent is introduced with <strong>nga</strong>: <strong>u shkrua nga një poet</strong>. Relative clauses use <strong>që</strong> (who / that / which) or <strong>ku</strong> (where): <strong>burri që punon këtu</strong> (the man who works here), <strong>shtëpia ku jetoj</strong> (the house where I live). A more formal option is <strong>i cili / e cila</strong>.",
            examples: [
              { t: "Shtëpia u ndërtua në vitin 1990.", en: "The house was built in 1990." },
              { t: "Burri që punon këtu është mjek.", en: "The man who works here is a doctor." },
              { t: "Kjo është shtëpia ku jam rritur.", en: "This is the house where I grew up." }
            ]
          },
          vocab: [
            { t: "u ndërtua", en: "it was built", ipa: "oo ndur-TOO-ah" },
            { t: "u hap", en: "it opened / was opened", ipa: "oo hahp" },
            { t: "u mbyll", en: "it closed / was closed", ipa: "oo mbewll" },
            { t: "u shkrua", en: "it was written", ipa: "oo SHKROO-ah" },
            { t: "u botua", en: "it was published", ipa: "oo boh-TOO-ah" },
            { t: "u themelua", en: "it was founded", ipa: "oo theh-meh-LOO-ah" },
            { t: "u gjet", en: "it was found", ipa: "oo jet" },
            { t: "u zgjodh", en: "he / she was elected", ipa: "oo zgyohdh" },
            { t: "që", en: "who / that / which", ipa: "chuh" },
            { t: "ku", en: "where", ipa: "koo" },
            { t: "i cili", en: "who / which (formal, masculine)", ipa: "ee TSEE-lee" },
            { t: "e cila", en: "who / which (formal, feminine)", ipa: "eh TSEE-lah" }
          ],
          phrases: [
            { t: "Shtëpia u ndërtua në vitin 1990.", en: "The house was built in 1990." },
            { t: "Libri që lexova ishte shumë i mirë.", en: "The book I read was very good." },
            { t: "Kjo është shtëpia ku jam rritur.", en: "This is the house where I grew up." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Kur u ndërtua kjo kala?", en: "When was this castle built?" },
            { speaker: "Ti", t: "Nuk e di, por është shumë e vjetër.", en: "I don't know, but it is very old." },
            { speaker: "Ana", t: "Burri që punon në hyrje ndoshta e di.", en: "The man who works at the entrance probably knows." }
          ]
        }
      ]
    },

    // ============================== LEVEL 7 ==============================
    { id: 7, title: "Level 7 · Upper-Intermediate", cefr: "B2",
      subtitle: "Idioms, wishes, the admirative, and native-speed talk", color: "#1098AD",
      units: [
        { id: "7.1", title: "Wishes, Blessings & Idioms", icon: "🧠",
          grammar: {
            title: "The optative: Albanian's wishing mood",
            explanation: "Albanian has a special <strong>optative</strong> mood used for blessings and wishes. It is built into everyday speech: <strong>Paç fat!</strong> (may you have luck = good luck), <strong>Rrofsh!</strong> (may you live = thanks / cheers), <strong>Kalofsh mirë!</strong> (may you pass the time well = have a good time). For several people the endings change: <strong>Paçi fat!</strong>, <strong>Kaloni mirë!</strong>. Learn these as set expressions first, then recognize the pattern.",
            examples: [
              { t: "Paç fat!", en: "Good luck! (to one person)" },
              { t: "Udhë e mbarë!", en: "Have a good trip!" },
              { t: "Gjithë të mirat!", en: "All the best!" }
            ]
          },
          vocab: [
            { t: "Paç fat", en: "Good luck (informal)", ipa: "pahch faht" },
            { t: "Gëzuar", en: "Cheers / Congratulations", ipa: "guh-ZOO-ahr", emoji: "🥂" },
            { t: "Udhë e mbarë", en: "Have a good trip", ipa: "OO-dhuh eh MBAH-ruh", emoji: "🧳" },
            { t: "Gjithë të mirat", en: "All the best", ipa: "jeeth tuh MEE-raht" },
            { t: "Urime", en: "Congratulations / Best wishes", ipa: "oo-REE-meh", emoji: "🎉" },
            { t: "Gëzuar ditëlindjen", en: "Happy birthday", ipa: "guh-ZOO-ahr dee-tuh-LEEN-dyen", emoji: "🎂" },
            { t: "Kalofsh mirë", en: "Have a good time (informal)", ipa: "kah-LOHFSH MEE-ruh" },
            { t: "Rrofsh", en: "Thanks (lit. may you live)", ipa: "rrohfsh" },
            { t: "Si ia kalon?", en: "How are you getting on?", ipa: "see ee-ah kah-LOHN" },
            { t: "S'ka gjë", en: "It's nothing / no problem", ipa: "skah jyuh" },
            { t: "Të ka ngrënë macja gjuhën?", en: "Has the cat got your tongue?", ipa: "tuh kah NGRUH-nuh MAH-tsyah JOO-hun" },
            { t: "Dora dorën e lan", en: "One hand washes the other (proverb)", ipa: "DOH-rah DOH-run eh lahn" }
          ],
          phrases: [
            { t: "Paç fat me provimin!", en: "Good luck with the exam!" },
            { t: "Gëzuar ditëlindjen! Gjithë të mirat!", en: "Happy birthday! All the best!" },
            { t: "Udhë e mbarë dhe kalofsh mirë!", en: "Have a good trip and a good time!" }
          ],
          dialogue: [
            { speaker: "Ana", t: "Nesër kam provimin e fundit.", en: "Tomorrow I have my last exam." },
            { speaker: "Ti", t: "Paç fat! Je gati?", en: "Good luck! Are you ready?" },
            { speaker: "Ana", t: "Rrofsh! Shpresoj që po.", en: "Thanks! I hope so." }
          ]
        },
        { id: "7.2", title: "The Admirative: Surprise & Hearsay", icon: "😮",
          grammar: {
            title: "The admirative mood (habitore)",
            explanation: "Albanian has a special mood for <strong>surprise</strong> and for <strong>information you did not see yourself</strong> (a discovery, or hearsay). It is often best translated with \"apparently\", \"it turns out\" or an exclamation. The present admirative of <strong>jam</strong> is <strong>qenkam, qenke, qenka, qenkemi, qenkeni, qenkan</strong>; of <strong>kam</strong> it is <strong>paskam, paske, paska, paskemi, paskeni, paskan</strong> (+ participle). You will mostly hear the 3rd person and <strong>paske</strong>.",
            examples: [
              { t: "Qenka vonë!", en: "Oh, it is late! (I just realized)" },
              { t: "Sa i bukur qenka ky qytet!", en: "How beautiful this city turns out to be!" },
              { t: "Paske ardhur!", en: "So you have come! (I didn't expect it)" },
              { t: "Paskam harruar çelësat!", en: "I seem to have forgotten the keys!" }
            ]
          },
          vocab: [
            { t: "qenka", en: "so it is / apparently is", ipa: "CHEN-kah" },
            { t: "qenke", en: "so you are / apparently", ipa: "CHEN-keh" },
            { t: "paska", en: "so he / she has (apparently)", ipa: "PAHS-kah" },
            { t: "paske", en: "so you have (apparently)", ipa: "PAHS-keh" },
            { t: "çelës", en: "key", ipa: "CHEH-luhs", emoji: "🔑" },
            { t: "harroj", en: "I forget", ipa: "hah-ROY" },
            { t: "habitem", en: "I am surprised", ipa: "hah-BEE-tem" },
            { t: "me sa duket", en: "apparently", ipa: "meh sah DOO-keht" },
            { t: "mbase", en: "maybe", ipa: "MBAH-seh" },
            { t: "në fakt", en: "in fact", ipa: "nuh fahkt" },
            { t: "vërtet", en: "really / truly", ipa: "vuhr-TEHT" },
            { t: "sigurisht", en: "certainly", ipa: "see-goo-REESHT" }
          ],
          phrases: [
            { t: "Qenka vonë! Duhet të iki.", en: "It's late already! I have to leave." },
            { t: "Sa i bukur qenka ky qytet!", en: "How beautiful this city is!" },
            { t: "Me sa duket, ka rënë shi gjithë natën.", en: "Apparently it rained all night." }
          ],
          dialogue: [
            { speaker: "Gent", t: "Ja, erdha!", en: "Here I am, I came!" },
            { speaker: "Ti", t: "Paske ardhur! Mendova se nuk vije.", en: "So you came! I thought you weren't coming." },
            { speaker: "Gent", t: "Sigurisht që erdha.", en: "Of course I came." }
          ]
        },
        { id: "7.3", title: "Native-Speed Dialogues", icon: "🎙️",
          grammar: {
            title: "How people really talk",
            explanation: "In fast speech, <strong>nuk</strong> shrinks to <strong>s'</strong> before a verb: <strong>s'kam</strong> (I don't have), <strong>s'e di</strong> (I don't know), <strong>s'ka gjë</strong> (it's nothing). Short particles carry feeling: <strong>hajde</strong> (come on!), <strong>pra</strong> (so / well), <strong>more</strong> (friendly address, informal), <strong>pa merak</strong> (no worries). Listen for rhythm and set phrases, not word-by-word meaning.",
            examples: [
              { t: "S'e di.", en: "I don't know." },
              { t: "Hajde, shpejt!", en: "Come on, hurry!" },
              { t: "Pa merak, s'ka problem.", en: "No worries, no problem." }
            ]
          },
          vocab: [
            { t: "s'kam", en: "I don't have", ipa: "skahm" },
            { t: "s'e di", en: "I don't know", ipa: "seh dee" },
            { t: "s'ka problem", en: "no problem", ipa: "skah proh-BLEHM" },
            { t: "hajde", en: "come on", ipa: "HAHY-deh" },
            { t: "më thuaj", en: "tell me", ipa: "muh THOO-ahy" },
            { t: "ke të drejtë", en: "you are right", ipa: "keh tuh DREH-tuh" },
            { t: "pa merak", en: "no worries", ipa: "pah meh-RAHK" },
            { t: "mos u shqetëso", en: "don't worry", ipa: "mohs oo shcheh-TUH-soh" },
            { t: "Ç'kemi?", en: "What's up?", ipa: "CHEH-mee" },
            { t: "Ç'bën?", en: "What are you up to?", ipa: "chbuhn" },
            { t: "pra", en: "so / well", ipa: "prah" },
            { t: "shpejt", en: "quickly", ipa: "shpeht" }
          ],
          phrases: [
            { t: "Hajde, s'kemi shumë kohë!", en: "Come on, we don't have much time!" },
            { t: "S'e di, më thuaj ti.", en: "I don't know, you tell me." },
            { t: "Pa merak, s'ka problem.", en: "No worries, it's no problem." }
          ],
          dialogue: [
            { speaker: "Gent", t: "Ç'kemi? Ç'bën sot?", en: "What's up? What are you doing today?" },
            { speaker: "Ti", t: "S'kam shumë punë. Dua të dal me shokët.", en: "I don't have much work. I want to go out with friends." },
            { speaker: "Gent", t: "Hajde me ne! Do të shkojmë në qendër.", en: "Come with us! We're going downtown." },
            { speaker: "Ti", t: "Mirë, pa merak. Vij.", en: "OK, no worries. I'm coming." }
          ]
        }
      ]
    },

    // ============================== LEVEL 8 ==============================
    { id: 8, title: "Level 8 · Advanced", cefr: "C1",
      subtitle: "Abstract topics, reported speech, and register", color: "#0CA678",
      units: [
        { id: "8.1", title: "Abstract & Professional Vocabulary", icon: "💼",
          grammar: {
            title: "Formal and professional writing",
            explanation: "In professional settings use <strong>ju</strong> and polite forms, begin letters with <strong>I nderuar</strong> (Dear, masculine) or <strong>E nderuar</strong> (Dear, feminine), and close with <strong>Me respekt</strong> (Respectfully). Abstract nouns in Albanian often end in <strong>-im</strong>, <strong>-ësi</strong>, <strong>-ri</strong>: <strong>zhvillim</strong> (development), <strong>përgjegjësi</strong> (responsibility), <strong>liri</strong> (freedom).",
            examples: [
              { t: "Kam përvojë në fushën e ekonomisë.", en: "I have experience in the field of economics." },
              { t: "Me respekt,", en: "Respectfully," },
              { t: "Kjo është një përgjegjësi e madhe.", en: "This is a big responsibility." }
            ]
          },
          vocab: [
            { t: "punonjës", en: "employee", ipa: "poo-NOHN-yuhs" },
            { t: "drejtor", en: "director / manager", ipa: "dreh-TOHR" },
            { t: "takim", en: "meeting / appointment", ipa: "tah-KEEM" },
            { t: "kontratë", en: "contract", ipa: "kohn-TRAH-tuh" },
            { t: "pagë", en: "salary", ipa: "PAH-guh" },
            { t: "përvojë", en: "experience", ipa: "pur-VOH-yuh" },
            { t: "aftësi", en: "skill", ipa: "ahf-tuh-SEE" },
            { t: "projekt", en: "project", ipa: "proh-YEKT" },
            { t: "qeveri", en: "government", ipa: "cheh-veh-REE" },
            { t: "ekonomi", en: "economy", ipa: "eh-koh-noh-MEE" },
            { t: "shoqëri", en: "society", ipa: "shoh-chuh-REE" },
            { t: "liri", en: "freedom", ipa: "lee-REE" },
            { t: "përgjegjësi", en: "responsibility", ipa: "pur-jeh-juh-SEE" },
            { t: "zhvillim", en: "development", ipa: "zhvee-LLEEM" }
          ],
          phrases: [
            { t: "Kam përvojë në fushën e ekonomisë.", en: "I have experience in the field of economics." },
            { t: "Takimi me drejtorin është nesër.", en: "The meeting with the director is tomorrow." },
            { t: "I nderuar zotëri, ju shkruaj lidhur me një projekt.", en: "Dear Sir, I am writing to you regarding a project." }
          ],
          dialogue: [
            { speaker: "Drejtori", t: "Çfarë përvoje keni në këtë fushë?", en: "What experience do you have in this field?" },
            { speaker: "Ti", t: "Kam punuar pesë vjet në një kompani të madhe.", en: "I worked for five years at a large company." },
            { speaker: "Drejtori", t: "Shumë mirë. Kur mund të filloni?", en: "Very good. When can you start?" }
          ]
        },
        { id: "8.2", title: "Reported Speech & the News", icon: "🗞️",
          grammar: {
            title: "Reporting what others say",
            explanation: "Reported speech is introduced by <strong>se</strong> or <strong>që</strong>: <strong>Ai tha se do të vijë</strong> (He said he would come). Questions become <strong>nëse</strong> clauses: <strong>Më pyeti nëse kam kohë</strong> (He asked me if I have time). Useful frames for news and hearsay: <strong>sipas</strong> (according to), <strong>thuhet se</strong> (it is said that), <strong>dëgjova se</strong> (I heard that). The admirative also marks hearsay: <strong>Ana paska ardhur</strong> (Ana has apparently come).",
            examples: [
              { t: "Ajo më tha se do të vijë nesër.", en: "She told me she will come tomorrow." },
              { t: "Më pyeti nëse kam kohë.", en: "He asked me whether I have time." },
              { t: "Sipas lajmeve, nesër do të bjerë shi.", en: "According to the news, it will rain tomorrow." }
            ]
          },
          vocab: [
            { t: "thotë", en: "he / she says", ipa: "THOH-tuh" },
            { t: "tha", en: "he / she said", ipa: "thah" },
            { t: "pyet", en: "he / she asks", ipa: "pyeht" },
            { t: "përgjigjem", en: "I answer", ipa: "pur-JEE-jem" },
            { t: "njoftoj", en: "I inform", ipa: "nyohf-TOY" },
            { t: "deklaroj", en: "I declare", ipa: "deh-klah-ROY" },
            { t: "sipas", en: "according to", ipa: "SEE-pahs" },
            { t: "thuhet se", en: "it is said that", ipa: "THOO-heht seh" },
            { t: "dëgjova se", en: "I heard that", ipa: "duh-JOH-vah seh" },
            { t: "lajm", en: "news", ipa: "lahym", emoji: "📰" },
            { t: "gazetë", en: "newspaper", ipa: "gah-ZEH-tuh", emoji: "🗞️" },
            { t: "intervistë", en: "interview", ipa: "een-tehr-VEES-tuh" }
          ],
          phrases: [
            { t: "Ajo më tha se do të vijë nesër.", en: "She told me she will come tomorrow." },
            { t: "Sipas lajmeve, nesër do të bjerë shi.", en: "According to the news, it will rain tomorrow." },
            { t: "Dëgjova se ke gjetur punë të re.", en: "I heard that you have found a new job." }
          ],
          dialogue: [
            { speaker: "Ana", t: "E dëgjove lajmin?", en: "Did you hear the news?" },
            { speaker: "Ti", t: "Jo. Çfarë thanë?", en: "No. What did they say?" },
            { speaker: "Ana", t: "Thanë se rruga do të mbyllet nesër.", en: "They said the road will be closed tomorrow." }
          ]
        },
        { id: "8.3", title: "Register, Dialects & Kosovo vs. Albania", icon: "🗺️",
          grammar: {
            title: "Gheg and Tosk",
            explanation: "Albanian has two major dialect groups. <strong>Tosk</strong> (south) is the basis of the standard language used in schools and media in Albania. <strong>Gheg</strong> (north) is spoken in northern Albania, Kosovo, and among Albanians in North Macedonia and Montenegro; Kosovars often speak Gheg in daily life and the standard in writing. Typical differences: Gheg <strong>çka</strong> vs. standard <strong>çfarë</strong> (what), <strong>qysh</strong> vs. <strong>si</strong> (how), <strong>tash</strong> vs. <strong>tani</strong> (now), and the Gheg infinitive <strong>me shkue</strong> (to go) where the standard uses a <strong>të</strong> clause. Everyone understands the standard, and being polite (<strong>ju</strong>, <strong>zotëri</strong>, <strong>zonjë</strong>) works everywhere.",
            examples: [
              { t: "Çka po bën?", en: "What are you doing? (Gheg / Kosovo)" },
              { t: "Çfarë po bën?", en: "What are you doing? (standard)" },
              { t: "Tash vij.", en: "I'm coming now. (Gheg)" }
            ]
          },
          vocab: [
            { t: "gjuha standarde", en: "the standard language", ipa: "JOO-hah stahn-DAHR-deh" },
            { t: "dialekt", en: "dialect", ipa: "dee-ah-LEKT" },
            { t: "gegërisht", en: "in Gheg", ipa: "geh-guh-REESHT" },
            { t: "toskërisht", en: "in Tosk", ipa: "tohs-kuh-REESHT" },
            { t: "çka", en: "what (Gheg)", ipa: "chkah" },
            { t: "qysh", en: "how (Gheg)", ipa: "chewsh" },
            { t: "tash", en: "now (Gheg)", ipa: "tahsh" },
            { t: "tani", en: "now (standard)", ipa: "tah-NEE" },
            { t: "shpi", en: "house (Gheg)", ipa: "shpee" },
            { t: "zotëri", en: "sir / Mr.", ipa: "zoh-tuh-REE" },
            { t: "zonjë", en: "madam / Mrs.", ipa: "ZOHN-yuh" },
            { t: "Kosovë", en: "Kosovo", ipa: "KOH-soh-vuh" }
          ],
          phrases: [
            { t: "Në Kosovë shumë njerëz flasin gegërisht.", en: "In Kosovo many people speak Gheg." },
            { t: "Standardi bazohet në toskërisht.", en: "The standard is based on Tosk." },
            { t: "Qysh je? Çka po bën?", en: "How are you? What are you doing? (Gheg)" }
          ],
          dialogue: [
            { speaker: "Besa", t: "Qysh je? Çka po bën tash?", en: "How are you? What are you doing now? (Kosovo)" },
            { speaker: "Ti", t: "Mirë, faleminderit. Po mësoj shqip.", en: "Fine, thank you. I'm learning Albanian." },
            { speaker: "Besa", t: "Bravo! Edhe unë të ndihmoj.", en: "Well done! I'll help you too." }
          ]
        }
      ]
    },

    // ============================== LEVEL 9 ==============================
    { id: 9, title: "Level 9 · Fluency & Mastery", cefr: "C1–C2",
      subtitle: "Debate, polish, and Albanian culture", color: "#37B24D",
      units: [
        { id: "9.1", title: "Debate & Opinion", icon: "🗣️",
          grammar: {
            title: "Signposting your reasoning",
            explanation: "Fluent speakers signal their stance and structure: <strong>sipas mendimit tim</strong> (in my opinion), <strong>jam i mendimit se</strong> (I am of the opinion that), <strong>nga njëra anë ... nga ana tjetër</strong> (on the one hand ... on the other), <strong>në fund të fundit</strong> (when all is said and done), <strong>kjo varet nga</strong> (that depends on). Politely disagree with <strong>me gjithë respektin, nuk jam dakord</strong>.",
            examples: [
              { t: "Sipas mendimit tim, kjo është e vërtetë.", en: "In my opinion, this is true." },
              { t: "Nga njëra anë ke të drejtë, nga ana tjetër jo.", en: "On the one hand you're right, on the other hand not." },
              { t: "Kjo varet nga situata.", en: "That depends on the situation." }
            ]
          },
          vocab: [
            { t: "mendim", en: "opinion", ipa: "men-DEEM" },
            { t: "argument", en: "argument", ipa: "ahr-goo-MEHNT" },
            { t: "qëndrim", en: "stance / attitude", ipa: "chuhn-DREEM" },
            { t: "kundër", en: "against", ipa: "KOON-dur" },
            { t: "në favor", en: "in favor", ipa: "nuh fah-VOHR" },
            { t: "pavarësisht", en: "regardless", ipa: "pah-vah-ruh-SEESHT" },
            { t: "pikërisht", en: "precisely", ipa: "pee-kuh-REESHT" },
            { t: "dakord", en: "in agreement", ipa: "dah-KOHRD" },
            { t: "në fund të fundit", en: "after all", ipa: "nuh foond tuh FOON-deet" },
            { t: "kjo varet nga", en: "that depends on", ipa: "kyoh VAH-reht ngah" },
            { t: "jam i mendimit se", en: "I am of the opinion that", ipa: "yahm ee men-DEE-meet seh" },
            { t: "nuk jam dakord", en: "I do not agree", ipa: "nook yahm dah-KOHRD" }
          ],
          phrases: [
            { t: "Sipas mendimit tim, kjo është një ide e mirë.", en: "In my opinion, this is a good idea." },
            { t: "Me gjithë respektin, nuk jam dakord.", en: "With all due respect, I do not agree." },
            { t: "Nga njëra anë ke të drejtë, nga ana tjetër jo.", en: "On the one hand you're right, on the other not." }
          ],
          dialogue: [
            { speaker: "Ana", t: "Jam i mendimit se shkolla duhet të fillojë më vonë.", en: "I think school should start later." },
            { speaker: "Ti", t: "Me gjithë respektin, nuk jam plotësisht dakord. Kjo varet nga mosha.", en: "With all due respect, I don't fully agree. It depends on the age." },
            { speaker: "Ana", t: "Pikërisht, ke të drejtë.", en: "Exactly, you're right." }
          ]
        },
        { id: "9.2", title: "Pronunciation Polishing", icon: "🎧",
          grammar: {
            title: "Sounds that need precision",
            explanation: "Small sound differences change meaning in Albanian. Compare <strong>l</strong> and <strong>ll</strong> (<strong>mal</strong> mountain vs. <strong>mall</strong> longing), <strong>d</strong> and <strong>dh</strong> (<strong>di</strong> I know vs. <strong>dhi</strong> goat), <strong>s</strong> and <strong>sh</strong> (<strong>si</strong> how vs. <strong>shi</strong> rain), <strong>q</strong> and <strong>ç</strong> (<strong>qaj</strong> I cry vs. <strong>çaj</strong> tea). The vowel <strong>ë</strong> is a weak, relaxed sound and is often shortened or dropped in fast speech. Practice the rolled <strong>rr</strong> (<strong>rrugë</strong>) separately from the single tap <strong>r</strong> (<strong>rosë</strong>).",
            examples: [
              { t: "mal — mall", en: "mountain — longing" },
              { t: "di — dhi", en: "I know — goat" },
              { t: "si — shi", en: "how — rain" },
              { t: "qaj — çaj", en: "I cry — tea" }
            ]
          },
          vocab: [
            { t: "mal", en: "mountain", ipa: "mahl", emoji: "⛰️" },
            { t: "mall", en: "longing / yearning", ipa: "mahll" },
            { t: "di", en: "I know", ipa: "dee" },
            { t: "dhi", en: "goat", ipa: "dhee", emoji: "🐐" },
            { t: "si", en: "how / like", ipa: "see" },
            { t: "shi", en: "rain", ipa: "shee", emoji: "🌧️" },
            { t: "qaj", en: "I cry", ipa: "chahy" },
            { t: "çaj", en: "tea", ipa: "chahy (ch, not the soft q)", emoji: "🍵" },
            { t: "rrugë", en: "street", ipa: "RROO-guh", emoji: "🛣️" },
            { t: "rosë", en: "duck", ipa: "ROH-suh", emoji: "🦆" },
            { t: "gjuhë", en: "language / tongue", ipa: "JOO-huh" },
            { t: "shqiptar", en: "Albanian (person)", ipa: "shchee-PTAHR" }
          ],
          phrases: [
            { t: "Rruga është e gjatë.", en: "The road is long." },
            { t: "Gjuha shqipe është e bukur.", en: "The Albanian language is beautiful." },
            { t: "Shtatë shqiptarë shkojnë në shkollë.", en: "Seven Albanians go to school." }
          ]
        },
        { id: "9.3", title: "Capstone: Culture & Free Conversation", icon: "🏆",
          grammar: {
            title: "Putting it all together",
            explanation: "You can now read short news, describe the past, express wishes and hypotheticals, and talk about culture. Albanian culture prizes <strong>mikpritja</strong> (hospitality) and <strong>besa</strong> (a word of honor). Famous figures include <strong>Skënderbeu</strong> (the 15th-century national hero), <strong>Naim Frashëri</strong> (poet), and <strong>Ismail Kadare</strong> (writer). Keep practicing by speaking with native speakers in both Albania and Kosovo.",
            examples: [
              { t: "Shqiptarët janë të njohur për mikpritjen e tyre.", en: "Albanians are known for their hospitality." },
              { t: "Ismail Kadare është shkrimtar i njohur.", en: "Ismail Kadare is a well-known writer." }
            ]
          },
          vocab: [
            { t: "Shqipëri", en: "Albania", ipa: "shchee-puh-REE" },
            { t: "histori", en: "history / story", ipa: "hees-toh-REE" },
            { t: "kulturë", en: "culture", ipa: "kool-TOO-ruh" },
            { t: "letërsi", en: "literature", ipa: "leh-tur-SEE" },
            { t: "shkrimtar", en: "writer", ipa: "shkreem-TAHR" },
            { t: "poet", en: "poet", ipa: "poh-EHT" },
            { t: "këngë", en: "song", ipa: "KUN-guh", emoji: "🎵" },
            { t: "valle", en: "folk dance", ipa: "VAH-lleh", emoji: "💃" },
            { t: "traditë", en: "tradition", ipa: "trah-DEE-tuh" },
            { t: "mikpritje", en: "hospitality", ipa: "meek-PREE-tyeh" },
            { t: "besë", en: "word of honor", ipa: "BEH-suh" },
            { t: "flamur", en: "flag", ipa: "FLAH-moor", emoji: "🚩" }
          ],
          phrases: [
            { t: "Shqiptarët janë të njohur për mikpritjen e tyre.", en: "Albanians are known for their hospitality." },
            { t: "Ismail Kadare është shkrimtar i njohur.", en: "Ismail Kadare is a well-known writer." },
            { t: "Më pëlqen shumë kultura shqiptare.", en: "I really like Albanian culture." }
          ],
          dialogue: [
            { speaker: "Besa", t: "Përshëndetje! Si e ke emrin?", en: "Hello! What's your name?" },
            { speaker: "Ti", t: "Quhem ___. Po mësoj shqip dhe më pëlqen shumë.", en: "My name is ___. I'm learning Albanian and I like it a lot." },
            { speaker: "Besa", t: "Bravo! Flet shumë mirë. Çfarë të pëlqen më shumë?", en: "Well done! You speak very well. What do you like most?" },
            { speaker: "Ti", t: "Më pëlqen mikpritja dhe muzika shqiptare.", en: "I like the hospitality and Albanian music." }
          ]
        }
      ]
    }
  ]
};
