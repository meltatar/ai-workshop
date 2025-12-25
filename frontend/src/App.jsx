
import React, { useEffect, useState } from "react";
import { CheckCircle, XCircle, Loader2, Sparkles } from "lucide-react";

const backendUrl = import.meta.env.VITE_BACKEND_URL || "http://localhost:8000";

function OptionButton({ option, selected, correct, onClick, disabled }) {
  const isCorrect = selected && option === correct;
  const isWrong = selected && option !== correct;
  return (
    <button
      className={`w-full px-6 py-3 rounded-xl border-2 text-lg font-medium transition-all mb-2 flex items-center gap-2
        ${selected ? (isCorrect ? "border-primary bg-primary/10 text-primary" : "border-red-500 bg-red-100 text-red-700") : "border-surface bg-surface hover:border-primary hover:bg-primary/5"}
        ${disabled ? "opacity-60 cursor-not-allowed" : "cursor-pointer"}`}
      onClick={onClick}
      disabled={disabled}
    >
      {isCorrect && <CheckCircle className="text-primary" size={22} />}
      {isWrong && <XCircle className="text-red-500" size={22} />}
      {option}
    </button>
  );
}

export default function App() {
  const [data, setData] = useState(null);
  const [selected, setSelected] = useState(null);
  const [feedback, setFeedback] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    fetch(`${backendUrl}/practice`)
      .then((r) => r.json())
      .then((d) => {
        setData(d);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }, []);

  function choose(opt) {
    setSelected(opt);
    setFeedback(opt === data.quiz.correct_answer ? "Correct! 🎉" : "Wrong! ❌");
  }

  function next() {
    setLoading(true);
    setData(null);
    setSelected(null);
    setFeedback(null);
    fetch(`${backendUrl}/practice`)
      .then((r) => r.json())
      .then((d) => {
        setData(d);
        setLoading(false);
      })
      .catch(() => setLoading(false));
  }

  return (
    <div className="min-h-screen bg-background flex flex-col items-center justify-center px-4">
      <div className="w-full max-w-xl bg-surface rounded-2xl shadow-xl p-8 border border-primary/20">
        <div className="flex items-center gap-2 mb-4">
          <Sparkles className="text-accent" size={32} />
          <h1 className="text-3xl font-extrabold text-primary tracking-tight">English Words Practice</h1>
        </div>
        {loading || !data ? (
          <div className="flex flex-col items-center justify-center py-16">
            <Loader2 className="animate-spin text-primary mb-2" size={32} />
            <span className="text-lg text-primary">Loading...</span>
          </div>
        ) : (
          <>
            <div className="mb-6">
              <h2 className="text-2xl font-bold text-accent mb-1">
                {data.word} <span className="text-base text-primary/70">({data.level})</span>
              </h2>
              <p className="text-base text-gray-700 italic mb-2">
                <span className="font-bold">Example:</span> {data.example_sentence}
              </p>
            </div>
            <div className="quiz mb-6">
              <p className="text-lg font-semibold mb-3 text-primary">
                {data.quiz.question}
              </p>
              <div className="flex flex-col gap-2">
                {data.quiz.options.map((o, i) => (
                  <OptionButton
                    key={i}
                    option={o}
                    selected={selected === o}
                    correct={data.quiz.correct_answer}
                    onClick={() => choose(o)}
                    disabled={!!selected}
                  />
                ))}
              </div>
              {feedback && (
                <div className={`mt-4 text-xl font-bold ${feedback.startsWith("Correct") ? "text-primary" : "text-red-500"}`}>
                  {feedback}
                </div>
              )}
            </div>
            <button
              className="mt-2 px-6 py-3 rounded-xl bg-primary text-white font-bold text-lg shadow hover:bg-accent transition-all"
              onClick={next}
              disabled={loading}
            >
              Next
            </button>
          </>
        )}
      </div>
      <footer className="mt-8 text-sm text-primary/60">Powered by FastAPI, React, shadcn/ui</footer>
    </div>
  );
}
