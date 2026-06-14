import React, { useState } from 'react';
import styles from '../styles/Home.module.css';

interface QuizScore {
  'IBS-D': number;
  'IBS-C': number;
  'Stress': number;
  'Women': number;
}

interface QuizQuestion {
  id: string;
  text: string;
  options: Array<{
    text: string;
    scores: QuizScore;
  }>;
}

const quizQuestions: QuizQuestion[] = [
  {
    id: 'q1',
    text: 'Wie ist deine Verdauung typischerweise?',
    options: [
      {
        text: '☕ Häufig weich oder flüssig',
        scores: { 'IBS-D': 3, 'IBS-C': 0, 'Stress': 1, 'Women': 1 }
      },
      {
        text: '🐢 Eher selten und fest',
        scores: { 'IBS-D': 0, 'IBS-C': 3, 'Stress': 1, 'Women': 1 }
      },
      {
        text: '⚖️ Wechselt zwischen beiden',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 2, 'Women': 2 }
      },
      {
        text: '❓ Ändert sich je nach Situation',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 2, 'Women': 2 }
      }
    ]
  },
  {
    id: 'q2',
    text: 'Wie oft hast du Bauchbeschwerden pro Woche?',
    options: [
      {
        text: 'Täglich oder fast täglich',
        scores: { 'IBS-D': 3, 'IBS-C': 3, 'Stress': 2, 'Women': 2 }
      },
      {
        text: '3-5 Mal pro Woche',
        scores: { 'IBS-D': 2, 'IBS-C': 2, 'Stress': 2, 'Women': 2 }
      },
      {
        text: '1-2 Mal pro Woche',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Weniger als 1 Mal pro Woche',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  },
  {
    id: 'q3',
    text: 'Reagiert dein Bauch auf Stress?',
    options: [
      {
        text: 'Ja, sehr stark – vor Meetings, Tests, etc.',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 3, 'Women': 2 }
      },
      {
        text: 'Eher ja, aber nicht immer',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 2, 'Women': 2 }
      },
      {
        text: 'Kaum – mein Reizdarm ist unabhängig',
        scores: { 'IBS-D': 2, 'IBS-C': 2, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Weiß nicht genau',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      }
    ]
  },
  {
    id: 'q4',
    text: 'Hast du Blähungen oder Bauchkrämpfe?',
    options: [
      {
        text: 'Ja, sehr oft und intensiv',
        scores: { 'IBS-D': 2, 'IBS-C': 3, 'Stress': 2, 'Women': 2 }
      },
      {
        text: 'Ja, aber nicht so intensiv',
        scores: { 'IBS-D': 1, 'IBS-C': 2, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Manchmal',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Nein, nicht wirklich',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  },
  {
    id: 'q5',
    text: 'Wie ist dein Schlafmuster?',
    options: [
      {
        text: 'Schlecht – ich schlafe wenig oder unruhig',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 3, 'Women': 2 }
      },
      {
        text: 'Mittelmäßig – manchmal Schlafprobleme',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 2, 'Women': 2 }
      },
      {
        text: 'Gut – ich schlafe normal',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Sehr gut – ich bin ausgeruht',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  },
  {
    id: 'q6',
    text: 'Wie viel Koffein (Kaffee, Tee) trinkst du täglich?',
    options: [
      {
        text: '3+ Tassen oder mehr',
        scores: { 'IBS-D': 3, 'IBS-C': 1, 'Stress': 2, 'Women': 1 }
      },
      {
        text: '1-2 Tassen',
        scores: { 'IBS-D': 2, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Wenig oder gar keins',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Wechselt, je nachdem',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      }
    ]
  },
  {
    id: 'q7',
    text: 'Wie ist deine Bewegung/Aktivität?',
    options: [
      {
        text: 'Ich bin sehr aktiv – täglich Sport',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Ich bewege mich regelmäßig',
        scores: { 'IBS-D': 0, 'IBS-C': 1, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Ich bin eher inaktiv',
        scores: { 'IBS-D': 1, 'IBS-C': 2, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Sehr wenig Bewegung',
        scores: { 'IBS-D': 1, 'IBS-C': 3, 'Stress': 1, 'Women': 1 }
      }
    ]
  },
  {
    id: 'q8',
    text: 'Hast du weibliche Zyklen und ändern sich deine Symptome zyklisch?',
    options: [
      {
        text: 'Ja, meine Symptome sind zyklisch und rhythmisch',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 3 }
      },
      {
        text: 'Vielleicht – könnte ein Muster geben',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 2 }
      },
      {
        text: 'Nein, eher nicht',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      },
      {
        text: 'Nicht zutreffend (männlich/keine Zyklen)',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  },
  {
    id: 'q9',
    text: 'Welche Lebensmittel triggern deine Symptome am meisten?',
    options: [
      {
        text: 'Fettige, scharfe oder schwere Mahlzeiten',
        scores: { 'IBS-D': 3, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Ballaststoffreiches oder voluminöses Essen',
        scores: { 'IBS-D': 1, 'IBS-C': 2, 'Stress': 0, 'Women': 1 }
      },
      {
        text: 'Bestimmte Gemüsesorten oder FODMAP',
        scores: { 'IBS-D': 2, 'IBS-C': 2, 'Stress': 0, 'Women': 1 }
      },
      {
        text: 'Alles trigert mich – es ist eher stress-abhängig',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 3, 'Women': 1 }
      }
    ]
  },
  {
    id: 'q10',
    text: 'Wie sehr beeinflusst der Reizdarm dein tägliches Leben?',
    options: [
      {
        text: 'Sehr – ich muss meine Aktivitäten ständig anpassen',
        scores: { 'IBS-D': 3, 'IBS-C': 2, 'Stress': 2, 'Women': 2 }
      },
      {
        text: 'Erheblich – es beeinflusst viel',
        scores: { 'IBS-D': 2, 'IBS-C': 2, 'Stress': 2, 'Women': 2 }
      },
      {
        text: 'Manchmal – aber ich komme zurecht',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Wenig – es stört mich kaum',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  },
  {
    id: 'q11',
    text: 'Wie schnell kommst du nach einem Essen zur Toilette?',
    options: [
      {
        text: 'Sehr schnell (in Minuten) – oft dringend',
        scores: { 'IBS-D': 3, 'IBS-C': 0, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Normal (30 Min bis 1 Std nach Essen)',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 1, 'Women': 1 }
      },
      {
        text: 'Langsam (mehrere Stunden)',
        scores: { 'IBS-D': 0, 'IBS-C': 2, 'Stress': 0, 'Women': 1 }
      },
      {
        text: 'Sehr langsam oder Toilettengang ist schwierig',
        scores: { 'IBS-D': 0, 'IBS-C': 3, 'Stress': 0, 'Women': 1 }
      }
    ]
  },
  {
    id: 'q12',
    text: 'Hast du schon verschiedene Diäten probiert?',
    options: [
      {
        text: 'Ja, viele – aber nichts hat lang geholfen',
        scores: { 'IBS-D': 2, 'IBS-C': 2, 'Stress': 3, 'Women': 2 }
      },
      {
        text: 'Ja, aber nur wenig Erfolg',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 2, 'Women': 1 }
      },
      {
        text: 'Eine oder zwei Diäten haben etwas geholfen',
        scores: { 'IBS-D': 1, 'IBS-C': 1, 'Stress': 0, 'Women': 1 }
      },
      {
        text: 'Nein, ich habe noch keine probiert',
        scores: { 'IBS-D': 0, 'IBS-C': 0, 'Stress': 0, 'Women': 0 }
      }
    ]
  }
];

export default function Home() {
  const [currentQuestion, setCurrentQuestion] = useState(0);
  const [quizAnswers, setQuizAnswers] = useState<QuizScore>({
    'IBS-D': 0,
    'IBS-C': 0,
    'Stress': 0,
    'Women': 0,
  });
  const [quizComplete, setQuizComplete] = useState(false);
  const [resultType, setResultType] = useState<string>('');
  const [selectedAction, setSelectedAction] = useState<string>('');
  const [showForm, setShowForm] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    phone: '',
  });

  const typeDescriptions: Record<string, { title: string; subtitle: string; description: string; icon: string; characteristics: string[] }> = {
    'IBS-D': {
      title: 'Diarrhea-Typ (IBS-D)',
      subtitle: 'Dein Reizdarm ist vom Durchfall-Typ geprägt',
      description: 'Du kämpfst mit weichem Stuhl, Dringlichkeit und plötzlichen Attacken. Dein Bauch reagiert besonders auf Lebensmittel und ist unterwegs dein größtes Problem.',
      icon: '☕',
      characteristics: [
        'Weicher oder flüssiger Stuhl (mehrmals täglich)',
        'Plötzliche Drangempfindung',
        'Besonders schlecht nach Essen oder Stress',
        'Unterwegs sehr belastend',
        'Oft mit Bauchkrämpfen verbunden'
      ]
    },
    'IBS-C': {
      title: 'Constipation-Typ (IBS-C)',
      subtitle: 'Dein Reizdarm ist vom Verstopfungs-Typ geprägt',
      description: 'Du kämpfst mit Verstopfung, Blähungen und einem trägen Darm. Der Bauch fühlt sich oft voll, gespannt oder blockiert an.',
      icon: '🐢',
      characteristics: [
        'Seltener Stuhlgang (weniger als 3x pro Woche)',
        'Harter oder klumpiger Stuhl',
        'Ständiges Völlegefühl und Blähungen',
        'Bauch wirkt aufgebläht und angespannt',
        'Oft ist mehr Bewegung und Wasser nötig'
      ]
    },
    'Stress-Type': {
      title: 'Stress-abhängiger Typ',
      subtitle: 'Dein Reizdarm ist stark stressabhängig',
      description: 'Dein Bauch reagiert sensitiv auf emotionale Belastung und mentale Überforderung. Stress, Angst oder Druck verstärken deine Symptome deutlich.',
      icon: '😰',
      characteristics: [
        'Symptome vor wichtigen Ereignissen verstärkt',
        'Bauch reagiert auf mentale Belastung',
        'Oft mit Schlafproblemen verbunden',
        'Entspannungspausen helfen deutlich',
        'Stressabbau ist der Schlüssel zur Verbesserung'
      ]
    },
    'Women-Type': {
      title: 'Hormonell-abhängiger Typ',
      subtitle: 'Dein Reizdarm folgt einem hormonellen Muster',
      description: 'Deine Symptome schwanken mit deinem Zyklus. Dein Reizdarm ist eng mit deinen hormonellen Schwankungen verknüpft.',
      icon: '🌙',
      characteristics: [
        'Symptome folgen deinem Zyklus',
        'Schlimmer während bestimmter Phasen',
        'Hormonelle Schwankungen sind der Auslöser',
        'Vorhersagbar und rhythmisch',
        'Spezifische Strategien pro Zyklus-Phase nötig'
      ]
    }
  };

  const handleQuizAnswer = (scores: QuizScore) => {
    const newScores: QuizScore = {
      'IBS-D': quizAnswers['IBS-D'] + scores['IBS-D'],
      'IBS-C': quizAnswers['IBS-C'] + scores['IBS-C'],
      'Stress': quizAnswers['Stress'] + scores['Stress'],
      'Women': quizAnswers['Women'] + scores['Women'],
    };
    setQuizAnswers(newScores);

    if (currentQuestion < quizQuestions.length - 1) {
      setCurrentQuestion(currentQuestion + 1);
    } else {
      calculateResult(newScores);
    }
  };

  const calculateResult = (scores: QuizScore) => {
    const maxScore = Math.max(scores['IBS-D'], scores['IBS-C'], scores['Stress'], scores['Women']);
    let type = 'IBS-D';

    if (scores['IBS-C'] === maxScore) type = 'IBS-C';
    if (scores['Stress'] === maxScore) type = 'Stress-Type';
    if (scores['Women'] === maxScore) type = 'Women-Type';

    setResultType(type);
    setQuizComplete(true);
  };

  const handleFormChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  const handleFormSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    console.log('Form submitted:', { ...formData, resultType });
    // TODO: Send to Zapier webhook
    alert('Vielen Dank! Wir werden dich bald kontaktieren.');
  };

  return (
    <div className={styles.container}>
      {/* BLOCK 1: Header + Quiz */}
      <section className={styles.quizBlock}>
        {!quizComplete ? (
          <>
            <div className={styles.quizHeader}>
              <p className={styles.breadcrumb}>Reizdarm-Betroffene</p>
              <h1>Finde heraus, welcher Reizdarm-Typ du bist!</h1>
              <p className={styles.subtext}>
                Durchfall, Blähungen, Krämpfe, Verstopfung oder Stress im Bauch?
                Unser wissenschaftlicher Test zeigt dir in 12 Fragen, welcher Reizdarm-Typ am besten zu deinen Beschwerden passt – und was dein Körper jetzt wirklich braucht.
              </p>
              <div className={styles.progressBar}>
                <div className={styles.progress} style={{ width: `${((currentQuestion + 1) / quizQuestions.length) * 100}%` }}></div>
              </div>
              <p className={styles.progressText}>Frage {currentQuestion + 1} von {quizQuestions.length}</p>
            </div>

            <div className={styles.quizQuestion}>
              <h2>{quizQuestions[currentQuestion].text}</h2>
              <div className={styles.quizOptions}>
                {quizQuestions[currentQuestion].options.map((option, index) => (
                  <button
                    key={index}
                    className={styles.quizOption}
                    onClick={() => handleQuizAnswer(option.scores)}
                  >
                    <div className={styles.optionText}>
                      <p>{option.text}</p>
                    </div>
                  </button>
                ))}
              </div>
            </div>
          </>
        ) : (
          <>
            {/* Result Header */}
            <div className={styles.quizResult}>
              <p className={styles.resultLabel}>Dein Ergebnis ist da</p>
              <h1>{typeDescriptions[resultType]?.title || resultType}</h1>
              <p className={styles.resultSubtext}>{typeDescriptions[resultType]?.description}</p>
            </div>

            {/* Result Details */}
            <div className={styles.resultDetails}>
              <div className={styles.resultIcon}>{typeDescriptions[resultType]?.icon}</div>
              <h2>{typeDescriptions[resultType]?.subtitle}</h2>
              <p className={styles.detailsText}>Jetzt kennst du deinen Typ. Mit dem richtigen Ansatz für deinen persönlichen Reizdarm-Typ können viele Menschen ihre Beschwerden deutlich reduzieren.</p>
              <div className={styles.characteristicsList}>
                {typeDescriptions[resultType]?.characteristics.map((char, idx) => (
                  <div key={idx} className={styles.characteristic}>
                    <span className={styles.checkmark}>✓</span>
                    <p>{char}</p>
                  </div>
                ))}
              </div>
            </div>

            {/* Action Selection */}
            <div className={styles.actionSelection}>
              <h2>Was möchtest du jetzt tun?</h2>
              <p className={styles.actionSubtext}>(Mehrere Optionen möglich)</p>
              <div className={styles.actionOptions}>
                <label className={styles.actionOption}>
                  <input
                    type="checkbox"
                    checked={selectedAction.includes('email')}
                    onChange={(e) => {
                      if (e.target.checked) {
                        setSelectedAction('email');
                      } else {
                        setSelectedAction('');
                      }
                    }}
                  />
                  <span className={styles.actionLabel}>Kurzbericht per E-Mail abwarten</span>
                </label>
                <label className={styles.actionOption}>
                  <input
                    type="checkbox"
                    checked={selectedAction.includes('call')}
                    onChange={(e) => {
                      if (e.target.checked) {
                        setSelectedAction('call');
                      } else {
                        setSelectedAction('');
                      }
                    }}
                  />
                  <span className={styles.actionLabel}>Vollständiges Ergebnisgespräch buchen (10 Min kostenlos)</span>
                </label>
                <label className={styles.actionOption}>
                  <input
                    type="checkbox"
                    checked={selectedAction.includes('products')}
                    onChange={(e) => {
                      if (e.target.checked) {
                        setSelectedAction('products');
                      } else {
                        setSelectedAction('');
                      }
                    }}
                  />
                  <span className={styles.actionLabel}>Akute Reizdarm-Produkte ansehen</span>
                </label>
              </div>
              <button className={styles.ctaButton} onClick={() => setShowForm(true)}>
                Auswahl bestätigen
              </button>
            </div>

            {/* Why Not Continue */}
            <div className={styles.whyNotSection}>
              <h2>Warum du nicht weiter raten solltest</h2>
              <p className={styles.whyText}>
                Dein Ergebnis zeigt: Es gibt mehrere mögliche Auslöser. Genau deshalb ist es schwer, sofort die richtige Lösung zu wählen.
              </p>
              <div className={styles.whyGrid}>
                <div className={styles.whyItem}>
                  <span className={styles.whyIcon}>🍽️</span>
                  <p><strong>Falsche Lebensmittel</strong> können deinen Darm immer wieder zusätzlich reizen.</p>
                </div>
                <div className={styles.whyItem}>
                  <span className={styles.whyIcon}>😰</span>
                  <p><strong>Stress</strong> kann Beschwerden verstärken, auch wenn du körperlich alles richtig machst.</p>
                </div>
                <div className={styles.whyItem}>
                  <span className={styles.whyIcon}>⏰</span>
                  <p><strong>Unregelmäßige Mahlzeiten</strong> können deinen Bauch schnell aus dem Gleichgewicht bringen.</p>
                </div>
                <div className={styles.whyItem}>
                  <span className={styles.whyIcon}>💊</span>
                  <p><strong>Akute Momente</strong> unterwegs brauchen meistens eine andere Lösung als zu Hause.</p>
                </div>
              </div>
            </div>

            {/* Next Steps */}
            <div className={styles.nextStepsSection}>
              <div className={styles.nextStepsLeft}>
                <h2>Keine Zeit für ein Gespräch?</h2>
                <p>Dann kannst du dir auch direkt unsere Lösungen für akute Reizdarm-Momente ansehen.</p>
                <div className={styles.miniReviews}>
                  <div className={styles.stars}>⭐⭐⭐⭐⭐</div>
                  <p>5.0 von 200+ Teilnehmern</p>
                </div>
              </div>
              <div className={styles.nextStepsRight}>
                <h3>Warum unsere Lösungen?</h3>
                <p>Für Menschen, die nicht weiter raten wollen, sondern direkt etwas Praktisches für akute Momente suchen</p>
                <ul className={styles.solutionsList}>
                  <li>✓ Für akute Reizdarm-Momente</li>
                  <li>✓ BauchGürtel für unterwegs</li>
                  <li>✓ Guides für typische Situationen</li>
                </ul>
                <button className={styles.productButton}>Produkte ansehen</button>
              </div>
            </div>
          </>
        )}
      </section>

      {/* BLOCK 2: Über vivoDarm */}
      <section className={styles.aboutBlock}>
        <div className={styles.aboutContent}>
          <div className={styles.aboutGrid}>
            <div className={styles.aboutImage}>
              <img src="/images/about-team.png" alt="VivoDarm Team" className={styles.aboutImg} />
            </div>
            <div className={styles.aboutText}>
              <p className={styles.aboutLabel}>Über VivoDarm</p>
              <h2>Wir sind die führende Reizdarm-Plattform</h2>
              <p>
                Bei VivoDarm entwickeln wir praktische und leicht zugängliche Lösungen für Menschen mit Reizdarm in Deutschland, Österreich und der Schweiz. Unser Team aus erfahrenen Gesundheitsexperten nutzt wissenschaftliche Erkenntnisse und echte Erfahrungen von Betroffenen, um deine Lebensqualität zu verbessern.
              </p>
              <button className={styles.ctaButton}>Kostenlos Self-Check starten</button>
            </div>
          </div>
        </div>
      </section>

      {/* BLOCK 3: Erklärung Reizdarm */}
      <section className={styles.explanationBlock}>
        <div className={styles.explanationGrid}>
          <div className={styles.explanationImage}>
            <img src="/images/explanation-ibs.png" alt="Reizdarm Illustration" className={styles.explanationImg} />
          </div>
          <div className={styles.explanationText}>
            <h2>So funktioniert dein Reizdarm wirklich</h2>
            <div className={styles.explanationContent}>
              <p>Du machst alles richtig.</p>
              <p>Du hast Diäten probiert.</p>
              <p>Du hast Supplements gekauft.</p>
              <p>Du vermeidest alles, was angeblich „schlecht" für deinen Darm ist.</p>
              <p><strong>Und trotzdem ist dein Reizdarm immer noch da.</strong></p>
              <br />
              <p>Das echte Problem: Es gibt keinen universellen Reizdarm. Reizdarm-D braucht andere Lösungen als Reizdarm-C. Stressbedingbe Beschwerden brauchen andere Strategien als hormonell bedingte Beschwerden. Trotzdem bekommst du fast alle dieselben Tipps.</p>
              <br />
              <p><strong>Das Problem ist nicht, dass du zu wenig tust.</strong></p>
              <p>Das Problem ist, dass du wahrscheinlich Ratschläge befolgst, die für andere funktionieren – aber nicht für dich. Deshalb ist es wichtig, deinen persönlichen Reizdarm-Typ zu kennen und Strategien zu finden, die speziell zu dir passen.</p>
            </div>
          </div>
        </div>
      </section>

      {/* BLOCK 4: Was du erwarten kannst */}
      <section className={styles.expectationBlock}>
        <h2>Das kannst du mit unserem vivoDarm-System erwarten</h2>
        <div className={styles.expectationGrid}>
          {[
            {
              icon: '🔍',
              title: 'Personalisierte Reizdarm-Analyse',
              desc: 'Erhalte eine detaillierte Bewertung deines individuellen Reizdarm-Typs durch unseren kostenlosen Self-Check. Unsere Analyse zeigt dir präzise auf, welche Auslöser bei dir wirken und wie du sie vermeiden kannst.'
            },
            {
              icon: '💚',
              title: 'Empathische Begleitung',
              desc: 'Profitiere von persönlicher und verständnisvoller Unterstützung durch unser erfahrenes Team. Wir verstehen deine täglichen Herausforderungen und bieten dir praktische Lösungen, die wirklich funktionieren.'
            },
            {
              icon: '💰',
              title: 'Komplettlösung ohne versteckte Kosten',
              desc: 'Genieße transparente Preisgestaltung für alle unsere Guides, Produkte und Supplements. Du zahlst nur für das, was du wirklich brauchst – ohne Überraschungen.'
            }
          ].map((item, index) => (
            <div key={index} className={styles.expectationCard}>
              <div className={styles.expectationIcon}>{item.icon}</div>
              <h3>{item.title}</h3>
              <p>{item.desc}</p>
            </div>
          ))}
        </div>
        <button className={styles.ctaButton}>Reizdarm-Typ herausfinden</button>
      </section>

      {/* BLOCK 5: Reviews */}
      <section className={styles.reviewsBlock}>
        <div className={styles.reviewsHeader}>
          <div className={styles.stars}>⭐⭐⭐⭐⭐</div>
          <p>5.0 von 200+ Teilnehmern</p>
        </div>
        <h2>So funktioniert dein Reizdarm wirklich</h2>
        <div className={styles.reviewsGrid}>
          {[
            {
              text: 'Endlich weiß ich, warum manche Tage besser sind als andere. Der Self-Check hat mir mehr erklärt als 3 Arztbesuche zusammen. Meine Beschwerden haben sich um 70% reduziert.',
              name: 'Julian M.',
              city: 'Hamburg'
            },
            {
              text: 'Der vivoDarm Bauchgürtel ist mein täglicher Begleiter geworden. Endlich kann ich wieder entspannt zur Arbeit gehen, ohne ständig Angst vor Krämpfen zu haben.',
              name: 'Charlotte L.',
              city: 'München'
            },
            {
              text: 'Die Fitness-Guides haben mir gezeigt, wie ich trotz Reizdarm aktiv bleiben kann. Meine Lebensqualität hat sich um 50% verbessert – ich fühle mich endlich wieder wie ich selbst.',
              name: 'Mark S.',
              city: 'Berlin'
            }
          ].map((review, index) => (
            <div key={index} className={styles.reviewCard}>
              <p>"{review.text}"</p>
              <strong>{review.name}</strong>
              <p>{review.city}</p>
            </div>
          ))}
        </div>
      </section>

      {/* BLOCK 6: Lead Capture Form */}
      {quizComplete && showForm && (
        <section className={styles.formBlock}>
          <h2>Dein personalisiertes Ergebnis erhalten</h2>
          <p className={styles.formSubtext}>Erhalte einen detaillierten Plan basierend auf deinem {resultType === 'Stress-Type' ? 'Stress-abhängigen Typ' : resultType === 'Women-Type' ? 'Hormonell-abhängigen Typ' : resultType}.</p>
          <form onSubmit={handleFormSubmit} className={styles.form}>
            <input
              type="text"
              name="name"
              placeholder="👤 Vor- und Nachname"
              value={formData.name}
              onChange={handleFormChange}
              required
            />
            <input
              type="email"
              name="email"
              placeholder="📧 E-Mail"
              value={formData.email}
              onChange={handleFormChange}
              required
            />
            <input
              type="tel"
              name="phone"
              placeholder="🌍 +49 Telefonnummer"
              value={formData.phone}
              onChange={handleFormChange}
            />
            <label className={styles.checkbox}>
              <input type="checkbox" required />
              Ich akzeptiere die <a href="#">Datenschutzerklärung</a>.
            </label>
            <button type="submit" className={styles.submitButton}>Mein Plan erhalten</button>
          </form>
        </section>
      )}

      {/* BLOCK 7: Reizdarm Typen */}
      <section className={styles.typesBlock}>
        <h2>Reizdarm Typen</h2>
        <p>Die unterschiedlichen Reizdarm Typen und die unterschiedlichen Handlungsschritte</p>
        <div className={styles.typesGrid}>
          {[
            {
              title: 'REIZDARM-D (Diarrhea-Typ)',
              what: 'Weicher oder flüssiger Stuhl. Oft mit plötzlichem Drang. Vor allem unterwegs sehr belastend.',
              help: 'Leichte Mahlzeiten. Weniger Fett, Schärfe und Kaffee. Ausreichend Wasser oder Kräutertee. Kurze Bewegung nach dem Essen. Bauchgürtel für akute Momente unterwegs.'
            },
            {
              title: 'REIZDARM-C (Constipation-Typ)',
              what: 'Verstopfung, Blähungen und ein träger Darm. Der Bauch fühlt sich oft voll, gespannt oder blockiert an.',
              help: 'Mehr Gemüse, Ballaststoffe und Vollkorn. Ausreichend Wasser über den Tag. Täglich Bewegung oder kurze Spaziergänge. Magnesium als mögliche Unterstützung.'
            },
            {
              title: 'STRESS-ABHÄNGIGER TYP',
              what: 'Beschwerden, die vor allem bei Stress auftreten. Der Bauch reagiert schnell auf Druck, Unruhe oder Überforderung.',
              help: 'Feste Essenszeiten und ein ruhiger Tagesrhythmus. Atemübungen, Yoga oder kurze Pausen. Weniger Koffein und Reizüberflutung. Guter Schlaf und regelmäßige Erholung. 4-7-8-Atmung für akute Stressmomente.'
            }
          ].map((type, index) => (
            <div key={index} className={styles.typeCard}>
              <h3>{type.title}</h3>
              <div>
                <strong>Was ist das?</strong>
                <p>{type.what}</p>
              </div>
              <div>
                <strong>Was hilft?</strong>
                <p>{type.help}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* BLOCK 8: Mission */}
      <section className={styles.missionBlock}>
        <h2>Unsere Mission</h2>
        <p>
          Bei VivoDarm entwickeln wir praktische und leicht zugängliche Lösungen für Menschen mit Reizdarm in Deutschland, Österreich und der Schweiz. Unser Team aus erfahrenen Gesundheitsexperten nutzt wissenschaftliche Erkenntnisse und echte Erfahrungen von Betroffenen, um deine Lebensqualität zu verbessern.
        </p>
        <p>
          Mit digitalem Self-Check, praktischen Guides und innovativen Produkten wie dem vivoDarm BauchGürtel begleiten wir dich auf dem Weg zu weniger Beschwerden.
        </p>
        <p>
          Mit personalisierten Lösungen, praktischen Guides und unseren innovativen Produkten begleiten wir dich auf dem Weg zu weniger Beschwerden und mehr Lebensqualität.
        </p>
      </section>

      {/* BLOCK 9: Final CTA */}
      <section className={styles.finalBlock}>
        <h2>Werde auch du zur Erfolgsgeschichte!</h2>
        <p>
          Starte jetzt deinen Weg zu weniger Beschwerden und mehr Lebensqualität. Unser kostenloses Beratungsgespräch zeigt dir, wie auch du deine Reizdarm-Symptome effektiv lindern kannst.
        </p>
        <button className={styles.ctaButton}>Kostenlos Self-Check starten</button>
      </section>
    </div>
  );
}
