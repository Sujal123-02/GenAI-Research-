# Knowledge Base for Hindi and Marathi Context-Guided Translation
# Directly derived from Context_Guided_Hindi_English_Translation.ipynb
# and Context_Guided_Marathi_English_Translation.ipynb

# Hindi Idiom & Figurative Knowledge Base
HINDI_KB = [
    {"expr": "नाक कटवाना", "idiom_en": "to lose face", "paraphrase_en": "to cause disgrace or embarrassment"},
    {"expr": "आँखों का तारा", "idiom_en": "apple of one's eye", "paraphrase_en": "someone very dear and precious"},
    {"expr": "दाल में कुछ काला", "idiom_en": "something smells fishy", "paraphrase_en": "something suspicious or foul play"},
    {"expr": "हाथ-पैर फूलना", "idiom_en": "to get cold feet", "paraphrase_en": "to panic with fear or anxiety"},
    {"expr": "पानी-पानी होना", "idiom_en": "dying of shame", "paraphrase_en": "profoundly embarrassed or mortified"},
    {"expr": "आग-बबूला होना", "idiom_en": "to see red", "paraphrase_en": "extremely enraged and furious"},
    {"expr": "तिल का ताड़ बनाना", "idiom_en": "to make a mountain out of a molehill", "paraphrase_en": "to exaggerate a trivial issue"},
    {"expr": "पैरों पर खड़ा होना", "idiom_en": "stand on one's own two feet", "paraphrase_en": "to be self-reliant and independent"},
    {"expr": "लोहे के चने चबाना", "idiom_en": "a hard nut to crack", "paraphrase_en": "to face an exceptionally difficult ordeal"},
    {"expr": "कलेजे पर साँप लोटना", "idiom_en": "green with envy", "paraphrase_en": "to be consumed by acute jealousy"},
    {"expr": "गाल बजाना", "idiom_en": "to blow one's own trumpet", "paraphrase_en": "to boast and brag empty words"},
    {"expr": "हवा लगना", "idiom_en": "picked up bad influences", "paraphrase_en": "to be adversely influenced by surroundings"}
]

# Marathi Idiom & Figurative Knowledge Base
MARATHI_KB = [
    {"expr": "नाक कापणे", "idiom_en": "to lose face", "paraphrase_en": "to cause disgrace or embarrassment"},
    {"expr": "डोळ्यांचे पारणे फेडणे", "idiom_en": "a sight for sore eyes", "paraphrase_en": "someone or something bringing great delight"},
    {"expr": "काळंबेरं असणे", "idiom_en": "something smells fishy", "paraphrase_en": "something suspicious or foul play"},
    {"expr": "हात-पाय गळणे", "idiom_en": "to get cold feet", "paraphrase_en": "to panic with fear or lose courage"},
    {"expr": "पाणी-पाणी होणे", "idiom_en": "dying of shame", "paraphrase_en": "profoundly embarrassed or mortified"},
    {"expr": "तिळपापड होणे", "idiom_en": "to see red", "paraphrase_en": "extremely enraged and furious"},
    {"expr": "राईचा पर्वत करणे", "idiom_en": "to make a mountain out of a molehill", "paraphrase_en": "to exaggerate a trivial issue"},
    {"expr": "पायावर उभा राहणे", "idiom_en": "stand on one's own two feet", "paraphrase_en": "to be self-reliant and independent"},
    {"expr": "पाणी फेरणे", "idiom_en": "all efforts went down the drain", "paraphrase_en": "to destroy all prior hard work"},
    {"expr": "लोखंडाचे चणे खाणे", "idiom_en": "a hard nut to crack", "paraphrase_en": "to face an extremely arduous challenge"},
    {"expr": "डोळ्यात धूळ फेकणे", "idiom_en": "to pull wool over one's eyes", "paraphrase_en": "to deceive and mislead someone"},
    {"expr": "जीव टांगणीला लागणे", "idiom_en": "to be on pins and needles", "paraphrase_en": "to be in a state of extreme anxiety and suspense"}
]

# Curated Sentences & Mappings for Hindi
HINDI_MAPPINGS = [
    {
        "input": "उसने भरी पंचायत में मेरी नाक कटवा दी।",
        "category": "idiom",
        "expression": "नाक कटवाना",
        "intended_meaning": "caused embarrassment or loss of face in front of the community",
        "proposed": "He disgraced me in front of the entire council.",
        "baseline": "He got my nose cut in the gathering.",
        "explanation": "Literal systems translate 'नाक' as 'nose' and 'कटवा दी' as 'cut', completely missing the idiom of humiliation/loss of face."
    },
    {
        "input": "गेंद लगने से खिलाड़ी की नाक पर गहरी चोट लग गई।",
        "category": "literal",
        "expression": "नाक पर चोट",
        "intended_meaning": "physical trauma to nasal organ",
        "proposed": "The player suffered a deep injury to his nose after being hit by the ball.",
        "baseline": "The player suffered a deep injury to his nose after being hit by the ball.",
        "explanation": "Contrastive literal pair: Here 'नाक' literally refers to the anatomical nose, properly distinguished from the idiom."
    },
    {
        "input": "वाह! तुमने तो कमाल ही कर दिया, पूरा काम बिगाड़ कर रख दिया।",
        "category": "sarcasm",
        "expression": "कमाल ही कर दिया",
        "intended_meaning": "mocking praise; the person actually ruined the entire project",
        "proposed": "Great job! You did wonders by completely ruining the entire work.",
        "baseline": "Wow! You did wonders, ruined all the work.",
        "explanation": "Naive literal systems translate 'कमाल ही कर दिया' as genuine praise, ignoring the sarcastic inversion in context."
    },
    {
        "input": "शांति पुरस्कार की बैठक में ही लोग आपस में लड़ने लगे।",
        "category": "irony",
        "expression": "शांति बैठक में लड़ना",
        "intended_meaning": "ironic contradiction of fighting taking place at a peace meeting",
        "proposed": "People started fighting amongst themselves right at the peace meeting.",
        "baseline": "People started fighting at the peace award meeting.",
        "explanation": "The irony of conflict erupting precisely at an assembly convened to celebrate peace is explicitly detected."
    },
    {
        "input": "कठिन समय में किसी ने साथ नहीं दिया, लेकिन वह अपने पैरों पर खड़ा रहा।",
        "category": "figurative",
        "expression": "पैरों पर खड़ा होना",
        "intended_meaning": "self-reliant, resilient, stood his ground independently",
        "proposed": "Nobody supported him in tough times, but he stood his ground.",
        "baseline": "Nobody supported in tough times, but he stood on his feet.",
        "explanation": "Literal translation 'stood on his feet' implies physical posture, whereas the figurative intent is financial/moral resilience."
    },
    {
        "input": "अचानक अधिकारियों की चुप्पी देखकर लगा कि दाल में कुछ काला है।",
        "category": "idiom",
        "expression": "दाल में कुछ काला",
        "intended_meaning": "presence of suspicion, deception, or foul play",
        "proposed": "Seeing the sudden silence of the officials, it felt that something fishy was going on.",
        "baseline": "Seeing the silence of officers, there is something black in the pulse.",
        "explanation": "Translates 'something black in the pulse' literally instead of the idiomatic equivalent 'something fishy'."
    },
    {
        "input": "रसोइये ने दाल में गिरे काले कंकड़ को बाहर निकाला।",
        "category": "literal",
        "expression": "दाल में काला कंकड़",
        "intended_meaning": "literal foreign particle found in food",
        "proposed": "The cook removed the black pebble that had fallen into the lentils.",
        "baseline": "The cook removed the black pebble that had fallen into the lentils.",
        "explanation": "Contrastive literal sentence where 'दाल' and 'काला' are purely culinary."
    },
    {
        "input": "समीर अपने माता-पिता के बुढ़ापे में उनकी आँखों का तारा है।",
        "category": "idiom",
        "expression": "आँखों का तारा",
        "intended_meaning": "deeply cherished, beloved, apple of someone's eye",
        "proposed": "Sameer is the apple of his elderly parents' eye.",
        "baseline": "Sameer is the star of his parents' eyes in old age.",
        "explanation": "Translates 'star of eyes' word-for-word instead of the true English idiom 'apple of one's eye'."
    },
    {
        "input": "परीक्षा हॉल में प्रश्नपत्र देखते ही छात्र के हाथ-पैर फूल गए।",
        "category": "idiom",
        "expression": "हाथ-पैर फूलना",
        "intended_meaning": "panicked and terrified with fear",
        "proposed": "The student panicked immediately upon seeing the exam paper.",
        "baseline": "The student's hands and feet swelled upon seeing the exam paper.",
        "explanation": "Literal translation absurdly claims physical swelling of limbs rather than psychological panic."
    },
    {
        "input": "चोरी पकड़े जाने पर नौकर शर्म से पानी-पानी हो गया।",
        "category": "idiom",
        "expression": "पानी-पानी होना",
        "intended_meaning": "mortified, overwhelmed by deep shame and embarrassment",
        "proposed": "Caught red-handed stealing, the servant was mortified with shame.",
        "baseline": "When caught stealing, the servant became water-water with shame.",
        "explanation": "Translates 'became water-water' literally instead of expressing profound humiliation."
    },
    {
        "input": "अपमानजनक बात सुनते ही वह गुस्से में आग-बबूला हो गया।",
        "category": "idiom",
        "expression": "आग-बबूला होना",
        "intended_meaning": "to see red, extremely enraged",
        "proposed": "Upon hearing the insulting remark, he flew into an extreme rage.",
        "baseline": "Hearing the insulting thing, he became fire-bubble with anger.",
        "explanation": "Translates 'fire-bubble' literally instead of expressing blind rage."
    },
    {
        "input": "उसने एक छोटी सी बात को लेकर तिल का ताड़ बना दिया।",
        "category": "idiom",
        "expression": "तिल का ताड़ बनाना",
        "intended_meaning": "exaggerating a trivial issue beyond proportion",
        "proposed": "He made a mountain out of a molehill over a trivial matter.",
        "baseline": "He made a palm tree out of a sesame seed over a small thing.",
        "explanation": "Translates 'palm tree out of sesame seed' instead of 'mountain out of a molehill'."
    },
    {
        "input": "भारत एक बहुभाषी और सांस्कृतिक रूप से समृद्ध देश है।",
        "category": "literal",
        "expression": "none",
        "intended_meaning": "direct informative assertion",
        "proposed": "India is a multilingual and culturally rich country.",
        "baseline": "India is a multilingual and culturally rich country.",
        "explanation": "Standard informational sentence where baseline and proposed both maintain accuracy."
    }
]

# Curated Sentences & Mappings for Marathi
MARATHI_MAPPINGS = [
    {
        "input": "त्याने संपूर्ण सभेसमोर माझे नाक कापले.",
        "category": "idiom",
        "expression": "नाक कापणे",
        "intended_meaning": "caused embarrassment or loss of face in front of the entire assembly",
        "proposed": "He disgraced me in front of the entire assembly.",
        "baseline": "He cut my nose in front of the entire assembly.",
        "explanation": "Naive literal systems translate 'नाक कापले' as physical mutilation ('cut my nose'), failing to detect the Marathi idiom for social humiliation."
    },
    {
        "input": "चेंडू लागल्यामुळे खेळाडूच्या नाकाला गंभीर दुखापत झाली.",
        "category": "literal",
        "expression": "नाकाला दुखापत",
        "intended_meaning": "physical injury to the nose",
        "proposed": "The player suffered an injury to his nose after being hit by the ball.",
        "baseline": "The player suffered an injury to his nose after being hit by the ball.",
        "explanation": "Contrastive literal pair: Distinguishes physical trauma to the nose from the idiomatic use of 'नाक'."
    },
    {
        "input": "छान! तू तर कमालच केलीस, सगळंच काम बिघडून ठेवलंस.",
        "category": "sarcasm",
        "expression": "कमालच केलीस",
        "intended_meaning": "mocking praise; the person actually ruined the entire task",
        "proposed": "Great job! You did wonders by completely ruining the work.",
        "baseline": "Nice! You did wonders, spoiled all the work.",
        "explanation": "Recognizes sarcastic irony: the superficial compliment 'छान! कमालच केलीस' actually reprimands disastrous failure."
    },
    {
        "input": "शांतता परिषदेच्या बैठकीतच लोक आपापसात हाणामारी करू लागले.",
        "category": "irony",
        "expression": "शांतता परिषदेत हाणामारी",
        "intended_meaning": "ironic contradiction of physical violence breaking out at a peace conference",
        "proposed": "People started fighting amongst themselves right at the peace meeting.",
        "baseline": "People started fighting amongst themselves at the peace conference.",
        "explanation": "Explicitly identifies situational irony where actions contradict the meeting's explicit premise."
    },
    {
        "input": "संकटकाळात कोणीही साथ दिली नाही, तरीही तो स्वतःच्या पायावर उभा राहिला.",
        "category": "figurative",
        "expression": "पायावर उभा राहणे",
        "intended_meaning": "self-reliant, independent, stood his ground through adversity",
        "proposed": "Nobody supported him in tough times, but he stood his ground.",
        "baseline": "Nobody supported in crisis, but he stood on his legs.",
        "explanation": "Standard machine translation naively outputs 'stood on his legs', missing the metaphor of economic and psychological independence."
    },
    {
        "input": "अचानक अधिकाऱ्यांची शांतता पाहून वाटले की नक्कीच काहीतरी काळंबेरं आहे.",
        "category": "idiom",
        "expression": "काळंबेरं असणे",
        "intended_meaning": "presence of suspicion or foul play",
        "proposed": "Seeing the sudden silence of the officials, it felt that something fishy was going on.",
        "baseline": "Looking at the silence of officers, surely there is some black and white.",
        "explanation": "Translates 'काळंबेरं' literally as 'black and white' instead of recognizing the idiom for suspicious foul play ('something fishy')."
    },
    {
        "input": "स्वयंपाक्याने डाळीत पडलेला काळा खडा बाहेर काढला.",
        "category": "literal",
        "expression": "डाळीत काळा खडा",
        "intended_meaning": "literal foreign particle found in food",
        "proposed": "The cook removed the black stone that had fallen into the lentils.",
        "baseline": "The cook removed the black stone that had fallen into the lentils.",
        "explanation": "Contrastive literal pair where black stone in lentils is purely physical."
    },
    {
        "input": "परीक्षा हॉलमध्ये प्रश्नपत्रिका पाहताच विद्यार्थ्याचे हात-पाय गळाले.",
        "category": "idiom",
        "expression": "हात-पाय गळणे",
        "intended_meaning": "paralyzed by extreme panic and anxiety",
        "proposed": "The student panicked immediately upon seeing the exam paper.",
        "baseline": "The student's hands and legs dropped upon seeing the question paper.",
        "explanation": "Translates 'हात-पाय गळाले' literally as 'hands and legs dropped' rather than recognizing extreme panic."
    },
    {
        "input": "चोरी पकडली गेल्यावर नोकर लाजेने पाणी-पाणी झाला.",
        "category": "idiom",
        "expression": "पाणी-पाणी होणे",
        "intended_meaning": "intense humiliation and shame",
        "proposed": "Caught red-handed stealing, the servant was mortified with shame.",
        "baseline": "When theft was caught, the servant became water-water with shame.",
        "explanation": "Translates 'became water-water' literally instead of expressing intense shame."
    },
    {
        "input": "विरोधकांचे वक्तव्य ऐकताच नेत्याचा तिळपापड झाला.",
        "category": "idiom",
        "expression": "तिळपापड होणे",
        "intended_meaning": "became extremely furious, flew into a rage",
        "proposed": "Hearing the rival's statement, the leader flew into an extreme rage.",
        "baseline": "Hearing the opponent's statement, the leader became sesame-papad.",
        "explanation": "Translates 'तिळपापड झाला' bizarrely as 'became sesame-papad' instead of the Marathi idiom for immense wrath."
    },
    {
        "input": "त्याच्या बेजबाबदार वागण्याने आमच्या कष्टावर पाणी फेरले.",
        "category": "idiom",
        "expression": "पाणी फेरणे",
        "intended_meaning": "destroyed all prior hard work and efforts",
        "proposed": "His irresponsible action ruined all our hard work.",
        "baseline": "His irresponsible behavior poured water over our hard work.",
        "explanation": "Literal systems translate 'poured water', failing to convey that efforts went completely down the drain."
    },
    {
        "input": "यूपीएससी परीक्षा उत्तीर्ण होणे म्हणजे लोखंडाचे चणे खाण्यासारखे आहे.",
        "category": "idiom",
        "expression": "लोखंडाचे चणे खाणे",
        "intended_meaning": "extremely arduous and challenging task",
        "proposed": "Clearing the UPSC exam is a very tough nut to crack.",
        "baseline": "Passing the UPSC exam is like eating iron grams.",
        "explanation": "Absurdly translates 'eating iron grams' literally instead of matching with the natural English idiom 'a tough nut to crack'."
    },
    {
        "input": "किरकोळ कारणावरून त्याने राईचा पर्वत केला.",
        "category": "idiom",
        "expression": "राईचा पर्वत करणे",
        "intended_meaning": "exaggerating a trivial matter",
        "proposed": "By blowing a minor matter out of proportion, he made a mountain out of a molehill.",
        "baseline": "He made a mountain of mustard seeds out of a minor matter.",
        "explanation": "Translates 'mountain of mustard seeds' instead of 'mountain out of a molehill'."
    },
    {
        "input": "शाब्बास! चार तास उशिरा येऊन तू आमच्यावर खूप मोठा उपकार केलास.",
        "category": "sarcasm",
        "expression": "उपकार केलास",
        "intended_meaning": "sarcastic complaint about being extraordinarily late",
        "proposed": "Bravo! By arriving four hours late, you really did us a huge favor.",
        "baseline": "Bravo! Coming four hours late, you did a very big favor on us.",
        "explanation": "Recognizes sarcastic context where praise for 'उपकार' is actually a sharp rebuke."
    },
    {
        "input": "महाराष्ट्र हे बहुभाषिक आणि सांस्कृतिकदृष्ट्या समृद्ध राज्य आहे.",
        "category": "literal",
        "expression": "none",
        "intended_meaning": "direct informational statement",
        "proposed": "Maharashtra is a multilingual and culturally rich state.",
        "baseline": "Maharashtra is a multilingual and culturally rich state.",
        "explanation": "General factual statement accurately rendered in both models."
    }
]
