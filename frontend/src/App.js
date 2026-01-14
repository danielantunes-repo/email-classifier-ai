import { useState } from "react";

function App() {
  const [email, setEmail] = useState("");
  const [resultado, setResultado] = useState(null);
  const [loading, setLoading] = useState(false);
  const [erro, setErro] = useState("");

  const enviarEmail = async () => {
    setLoading(true);
    setErro("");

    const formData = new FormData();
    formData.append("text", email);

    try {
      const response = await fetch("http://127.0.0.1:8000/analisar-email", {
        method: "POST",
        body: formData
      });

      const data = await response.json();
      setResultado(data); 
    } catch (error) {
      console.error(error);
      setErro("Erro ao conectar com o backend");
    }

    setLoading(false);
  };

  return (
    <div style={{ maxWidth: 600, margin: "40px auto", fontFamily: "Arial" }}>
      <h2>📧 Classificador Inteligente de Emails</h2>

      <textarea
        rows={8}
        placeholder="Cole o conteúdo do email aqui..."
        value={email}
        onChange={(e) => setEmail(e.target.value)}
        style={{ width: "100%", padding: 10 }}
      />

      <button onClick={enviarEmail} disabled={loading} style={{ marginTop: 10 }}>
        {loading ? "Processando..." : "Analisar Email"}
      </button>

      {erro && <p style={{ color: "red" }}>{erro}</p>}

      {resultado && (
        <div style={{ marginTop: 20 }}>
          <p><strong>Categoria:</strong> {resultado.categoria}</p>
          <p><strong>Resposta sugerida:</strong></p>
          <p>{resultado.resposta}</p>
          <small>Fonte: {resultado.source}</small>
        </div>
      )}
    </div>
  );
}

export default App;
