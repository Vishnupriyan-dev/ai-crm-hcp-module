import { useState } from "react";
import "./App.css";

function App() {

  const initialForm = {
    hcp_name: "",
    interaction_type: "",
    date: "",
    time: "",
    attendees: "",
    topics_discussed: "",
    sentiment: "",
    follow_up_actions: "",
    materials_shared: "",
    outcomes: ""
  };

  const [formData, setFormData] = useState(initialForm);
  const [message, setMessage] = useState("");
  const [aiResponse, setAiResponse] = useState("");
  const [loading, setLoading] = useState(false);


  const cleanData = (data) => {

    const cleaned = {};

    Object.keys(initialForm).forEach((key) => {

      const value = data[key];

      if (!value) cleaned[key] = "";
      else if (typeof value === "string" && value.toLowerCase() === "unknown")
        cleaned[key] = "";
      else cleaned[key] = value;

    });

    return cleaned;
  };


  const handleSend = async () => {

    if (!message.trim()) return;

    setLoading(true);
    setAiResponse("");

    try {

      const res = await fetch("http://localhost:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ message })
      });

      if (!res.ok) throw new Error("Server error");

      const data = await res.json();

      console.log("API RESPONSE:", data);


      // -----------------------------
      // EDIT TOOL RESPONSE
      // -----------------------------
      if (data.field && data.new_value) {

        setFormData(prev => ({
          ...prev,
          [data.field]: data.new_value
        }));

        setAiResponse(`Updated ${data.field} successfully.`);
      }


      // -----------------------------
      // EXTRACTION + VALIDATION
      // -----------------------------
      else if (Object.keys(data).length > 0) {

        const cleaned = cleanData(data);

        setFormData(prev => ({
          ...prev,
          ...cleaned
        }));


        // Validation message
        if (data.validation && data.validation.valid === false) {

          const missing = data.validation.missing_fields.join(", ");

          setAiResponse(`Missing required fields: ${missing}`);

        } else {

          setAiResponse("Interaction details extracted successfully.");

        }

      }


      // -----------------------------
      // FOLLOW UP QUESTION FROM AI
      // -----------------------------
      else if (data.response) {

        setAiResponse(data.response);

      }

    } catch (error) {

      console.error("Chat error:", error);
      setAiResponse("AI processing failed.");

    } finally {

      setLoading(false);
      setMessage("");

    }

  };


  const handleLog = async () => {

    try {

      const res = await fetch("http://localhost:8000/log", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify(formData)
      });

      if (!res.ok) throw new Error("Insert failed");

      setAiResponse("Interaction logged successfully.");

      setFormData(initialForm);

    } catch (error) {

      console.error("Insert error:", error);
      setAiResponse("Failed to log interaction.");

    }

  };


  return (

    <div className="container">

      <div className="left-panel">

        <h3>Interaction Details</h3>

        <div className="row">
          <input value={formData.hcp_name} readOnly placeholder="HCP Name" />
          <input value={formData.interaction_type} readOnly placeholder="Interaction Type" />
        </div>

        <div className="row">
          <input value={formData.date} readOnly placeholder="Date" />
          <input value={formData.time} readOnly placeholder="Time" />
        </div>

        <div className="row">
          <input value={formData.attendees} readOnly placeholder="Attendees" />
        </div>

        <div className="row">
          <textarea value={formData.topics_discussed} readOnly placeholder="Topics Discussed" />
        </div>

        <div className="row">
          <input value={formData.sentiment} readOnly placeholder="Sentiment" />
        </div>

        <div className="row">
          <textarea value={formData.follow_up_actions} readOnly placeholder="Follow Up Actions" />
        </div>

        <div className="row">
          <textarea value={formData.materials_shared} readOnly placeholder="Materials Shared" />
        </div>

        <div className="row">
          <textarea value={formData.outcomes} readOnly placeholder="Outcomes" />
        </div>

        <button onClick={handleLog}>
          Log Interaction
        </button>

      </div>


      <div className="right-panel">

        <h3>AI Assistant Chatbot</h3>

        <div className="chat-row">

          <textarea
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Describe interaction..."
          />

          <button onClick={handleSend} disabled={loading}>
            {loading ? "Processing..." : "Send"}
          </button>

        </div>

        {aiResponse && <p>{aiResponse}</p>}

      </div>

    </div>

  );
}

export default App;