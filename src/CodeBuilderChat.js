import React, { useState } from "react";
import FileTreeView from "./FileTreeView";
import JSZip from "jszip";
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { vscDarkPlus } from 'react-syntax-highlighter/dist/cjs/styles/prism';

// Helper function to process escaped characters in code content
function processCodeContent(content) {
  if (!content) return '';
  return content
    .replace(/\\n/g, '\n')
    .replace(/\\r/g, '\r')
    .replace(/\\t/g, '\t')
    .replace(/\\"/g, '"')
    .replace(/\\\\/g, '\\');
}

function CodeBlock({ code, language = "text" }) {
  // Map common language strings to Prism language names
  const getLanguage = (lang) => {
    const langMap = {
      'java': 'java',
      'javascript': 'javascript',
      'typescript': 'typescript',
      'python': 'python',
      'yaml': 'yaml',
      'json': 'json',
      'xml': 'xml',
      'sql': 'sql',
      'bash': 'bash',
      'shell': 'bash',
      'dockerfile': 'docker',
      'text': 'text',
      'properties': 'properties',
      'gradle': 'gradle',
      'maven': 'xml'
    };
    return langMap[lang?.toLowerCase()] || 'text';
  };

  const customStyle = {
    ...vscDarkPlus,
    'pre[class*="language-"]': {
      ...vscDarkPlus['pre[class*="language-"]'],
      background: '#1e1e1e',
      margin: 0,
      padding: '1em',
      borderRadius: '10px',
      fontSize: '0.9em',
      lineHeight: '1.4'
    },
    'code[class*="language-"]': {
      ...vscDarkPlus['code[class*="language-"]'],
      background: 'transparent',
      fontSize: '0.9em'
    }
  };

  return (
    <div style={{
      marginTop: "10px",
      marginBottom: "10px",
      borderRadius: "10px",
      border: "1px solid #333",
      overflow: "hidden",
      boxShadow: "0 2px 8px rgba(0,0,0,0.3)"
    }}>
      <SyntaxHighlighter
        language={getLanguage(language)}
        style={customStyle}
        customStyle={{
          margin: 0,
          background: '#1e1e1e',
          borderRadius: '10px'
        }}
        showLineNumbers={code && code.split('\n').length > 10}
        lineNumberStyle={{
          color: '#666',
          fontSize: '0.8em',
          minWidth: '2.5em',
          paddingRight: '1em',
          textAlign: 'right'
        }}
      >
        {code || ''}
      </SyntaxHighlighter>
    </div>
  );
}

export default function CodeBuilderChat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [selectedStack, setSelectedStack] = useState("spring-boot-java");

  const handleDeploy = async (deploymentType) => {
    const currentMessage = messages[messages.length - 1];
    if (!currentMessage || currentMessage.type === "user") return;
    
    try {
      setLoading(true);
      
      // Create deployment payload
      const deploymentData = {
        projectName: `api-${Date.now()}`,
        deploymentType,
        codeFiles: currentMessage.codeFiles,
        fileTree: currentMessage.fileTree,
        apiSpec: currentMessage.apiSpec
      };
      
      // Call deployment endpoint (you'll need to create this)
      const response = await fetch("/api/deploy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(deploymentData)
      });
      
      if (response.ok) {
        const result = await response.json();
        alert(`✅ Deployment started! ${result.message}`);
      } else {
        alert("❌ Deployment failed. Please check the console for details.");
      }
    } catch (error) {
      console.error("Deployment error:", error);
      alert("❌ Deployment failed. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const handleDownloadCode = () => {
    const currentMessage = messages[messages.length - 1];
    if (!currentMessage || currentMessage.type === "user") return;

    // Create a zip file with all the generated code
    const zip = new JSZip();

    // Add all code files to the zip
    if (currentMessage.codeFiles) {
      currentMessage.codeFiles.forEach(file => {
        zip.file(file.name, file.content);
      });
    }

    // Add API spec
    if (currentMessage.apiSpec) {
      zip.file("api-spec.yaml", currentMessage.apiSpec);
    }

    // Generate and download the zip file
    zip.generateAsync({ type: "blob" }).then(content => {
      const url = URL.createObjectURL(content);
      const a = document.createElement("a");
      a.href = url;
      a.download = `api-project-${Date.now()}.zip`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    });
  };

  const handleSend = async () => {
    setLoading(true);
    let requirements = input;
    if (file) {
      const text = await file.text();
      requirements += "\n" + text;
    }

    // Check if this is a follow-up question (there's already generated code)
    const hasGeneratedCode = messages.some(msg => msg.type === "agent" && msg.codeFiles && msg.codeFiles.length > 0);
    if (hasGeneratedCode) {
      requirements = `FOLLOW_UP_QUESTION: ${requirements}`;
    }

    try {
      const res = await fetch("https://saeieyo5k0.execute-api.us-east-1.amazonaws.com/default/CodeBuilderAPI", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ 
          input: requirements,
          stack: selectedStack ,
          sessionHistory: messages
        }),
      });

      // Try to parse as JSON
      let apiResponse;
      try {
        apiResponse = await res.json();
      } catch (e) {
        alert("API did not return valid JSON.");
        setLoading(false);
        return;
      }

      // If the response has a 'body' field, parse it; otherwise, use the object directly
      let data;
      if (apiResponse.body) {
        try {
          data = typeof apiResponse.body === "string" ? JSON.parse(apiResponse.body) : apiResponse.body;
        } catch (e) {
          // If parsing fails, fallback to showing the raw body
          data = { raw_output: apiResponse.body };
        }
      } else {
        data = apiResponse;
      }
      
      // Handle case where data might be wrapped in a "data" field
      if (data.data && typeof data.data === 'object') {
        // Extract the actual response from the data wrapper
        const actualData = data.data;
        actualData.requestS3Url = data.requestS3Url; // Keep the S3 URL
        data = actualData;
      }

      // Debug: Log the response to help troubleshoot
      console.log("API Response received:", data);
      console.log("Response keys:", Object.keys(data));

      // Handle both successful responses and simple errors
      setMessages([
        ...messages,
        { type: "user", text: input, file },
        { type: "agent", ...data },
      ]);

      setInput("");
      setFile(null);
      setLoading(false);
    } catch (err) {
      alert("Failed to fetch from the API. Please check your network or API Gateway settings.");
      setLoading(false);
    }
  };

  return (
    <div
      style={{
        minHeight: "100vh",
        width: "100vw",
        background: "#000",
        display: "flex", 
        flexDirection: "column", 
        alignItems: "center",
        justifyContent: "flex-start",
        position: "relative",
        overflow: "hidden"
      }}
    >
      {/* Blurred blobs for 3D effect */}
      <div style={{
        position: "fixed",
        top: 0, left: 0, width: "100vw", height: "100vh",
        zIndex: 0, pointerEvents: "none"
      }}>
        <div style={{ 
          position: "absolute", 
          top: "10%",
          left: "5%",
          width: 300,
          height: 300,
          background: "radial-gradient(circle at 30% 30%, #10a37f88 0%, #0000 80%)",
          filter: "blur(60px)",
          opacity: 0.7,
          zIndex: 0
        }} />
        <div style={{
          position: "absolute",
          bottom: "10%",
          right: "10%",
          width: 350,
          height: 350,
          background: "radial-gradient(circle at 70% 70%, #3b82f688 0%, #0000 80%)",
          filter: "blur(80px)",
          opacity: 0.5,
          zIndex: 0
        }} />
        <div style={{
          position: "absolute",
          top: "50%",
          right: "30%",
          width: 200,
          height: 200,
          background: "radial-gradient(circle at 50% 50%, #f59e4288 0%, #0000 80%)",
          filter: "blur(60px)",
          opacity: 0.4,
          zIndex: 0
        }} />
      </div>
      {/* Logo/Header */}
      <div style={{
        width: "100%",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        padding: "32px 0 24px 0"
      }}>
        <span style={{
          fontFamily: "Montserrat, Arial, sans-serif",
          fontWeight: 800,
          fontSize: "2.2rem",
          letterSpacing: "2px",
          color: "#10a37f",
          textShadow: "0 2px 16px rgba(16, 163, 126, 0.79)",
          animation: "App-logo-spin infinite 20s linear"
        }}>
          API BUILDER
        </span>
      </div>
      {/* Chat Window */}
      <div
        style={{
          width: "90vw",
          maxWidth: 1400,
          minWidth: 400,
          minHeight: "80vh",
          borderRadius: 18,
          boxShadow: "0 8px 32px 0 rgba(31, 38, 135, 0.37)",
          background: "linear-gradient(135deg,rgb(30, 33, 40) 60%,rgb(18, 18, 21) 100%)",
          display: "flex",
          flexDirection: "column",
          overflow: "hidden",
          zIndex: 1,
          fontSize: "1.18rem"
        }}
      >
        <div
          style={{
            flex: 1,
            overflowY: "auto",
            padding: "36px 48px 24px 48px",
            fontSize: "1.18rem",
            background: "transparent"
          }}
        >
          {messages.length === 0 ? (
            <div style={{ display: "flex", marginBottom: 24 }}>
              <div style={{ minWidth: 60, color: "#39ff14", fontSize: "1.3rem", fontWeight: 700, letterSpacing: "1px", alignSelf: "flex-start", marginTop: "2px", textAlign: "right" , marginLeft: "20px"}}>
                Agent
              </div>
              <div style={{
                background: "#343541",
                color: "#fff",
                borderRadius: 16,
                padding: "18px 22px",
                marginLeft: 12,
                fontSize: "1.2rem"
              }}>
                👋 Welcome! Enter your business requirements or upload a file to get started.
              </div>
            </div>
          ) : (
            messages.map((msg, idx) => (
              <div
                key={idx}
                style={{
                  display: "flex",
                  flexDirection: msg.type === "agent" ? "row-reverse" : "row",
                  alignItems: "flex-start",
                  marginBottom: 32,
                  fontSize: "1.18rem",
                  maxWidth: "90%",
                  minWidth: 0
                }}
              >
                {msg.type === "agent" && (
                  <div style={{
                    minWidth: 60,
                    color: "#39ff14",
                    fontSize: "1.3rem",
                    fontWeight: 700,
                    letterSpacing: "1px",
                    alignSelf: "flex-start",
                    marginTop: 0,
                    textAlign: "right",
                    marginLeft: 10
                  }}>
                    Agent
                  </div>
                )}
                {msg.type === "user" && (
                  <div style={{
                    minWidth: 60,
                    color: "#10a37f",
                    fontSize: "1.3rem",
                    fontWeight: 700,
                    letterSpacing: "1px",
                    alignSelf: "flex-start",
                    marginTop: 0,
                    textAlign: "left",
                    marginRight: 10
                  }}>
                    You
                  </div>
                )}
                <div style={{
                  background: msg.type === "user" ? "#10a37f" : "#343541",
                  color: "#fff",
                  borderRadius: 16,
                  padding: "18px 22px",
                  marginLeft: msg.type === "user" ? 0 : 12,
                  marginRight: msg.type === "user" ? 12 : 0,
                  fontSize: "1.2rem",
                  maxWidth: "80%",
                  boxShadow: "0 2px 8px rgba(0,0,0,0.12)"
                }}>
                  {msg.type === "user" ? (
                    <>
                      {msg.text}
                      {msg.file && <span style={{ marginLeft: 8 }}>(File: {msg.file.name})</span>}
                    </>
                  ) : (
                    <>
                      {/* Handle errors with simple display */}
                      {msg.error ? (
                        <div style={{ 
                          background: "#2d1b1b", 
                          padding: "20px",
                          borderRadius: "8px", 
                          border: "1px solid #dc2626",
                          marginBottom: "16px"
                        }}>
                          <div style={{ 
                            fontWeight: "bold",
                            marginBottom: "12px", 
                            fontSize: "1.2rem", 
                            color: "#ef4444"
                          }}>
                            ❌ Error: {msg.error}
                          </div>
                          
                          {msg.message && (
                            <div style={{ 
                              marginBottom: "12px", 
                              fontSize: "1.1rem",
                              color: "#fca5a5"
                            }}>
                              {msg.message}
                            </div>
                          )}

                          {msg.details && (
                            <div style={{
                              fontSize: "1.0rem",
                              color: "#d1d5db",
                              lineHeight: "1.5"
                            }}>
                              {msg.details}
                            </div>
                          )}
                          
                          {msg.raw_output && (
                            <div style={{
                              marginTop: "16px",
                              background: "#1a1a1a", 
                              padding: "12px", 
                              borderRadius: "6px",
                              fontSize: "0.9rem",
                              color: "#d1d5db",
                              fontFamily: "monospace",
                              whiteSpace: "pre-wrap",
                              maxHeight: "300px",
                              overflow: "auto"
                            }}>
                              {msg.raw_output}
                            </div>
                          )}

                          {msg.suggestion && (
                            <div style={{ 
                              background: "#1f2937", 
                              padding: "12px", 
                              borderRadius: "6px",
                              border: "1px solid #374151",
                              marginBottom: "16px"
                            }}>
                              <div style={{
                                fontWeight: "bold", 
                                marginBottom: "8px", 
                                color: "#10a37f",
                                fontSize: "1.0rem"
                              }}>
                                💡 Suggestion:
                              </div>
                              <div style={{ color: "#d1d5db", fontSize: "0.95rem" }}>
                                {msg.suggestion}
                              </div>
                            </div>
                          )}
                          
                          {msg.raw_output && (
                            <details style={{ marginTop: "16px" }}>
                              <summary style={{ 
                                color: "#9ca3af", 
                                cursor: "pointer",
                                fontSize: "0.9rem",
                                marginBottom: "8px"
                              }}>
                                🔍 View Raw Response
                              </summary>
                              <div style={{
                                background: "#111827",
                                padding: "12px",
                                borderRadius: "6px",
                                fontSize: "0.85rem",
                                color: "#9ca3af",
                                fontFamily: "monospace",
                                maxHeight: "200px",
                                overflowY: "auto",
                                whiteSpace: "pre-wrap"
                              }}>
                                {msg.raw_output}
                              </div>
                            </details>
                          )}
                        </div>
                      ) : (
                                                 <>
                           {/* Check if this is a follow-up explanation response */}
                           {msg.explanation && (
                             <div style={{ 
                               background: "#1a1a3a", 
                               padding: "16px", 
                               borderRadius: "8px", 
                               marginBottom: "16px",
                               border: "1px solid #3b82f6"
                             }}>
                               <div style={{ fontWeight: "bold", marginBottom: "8px", fontSize: "1.1rem", color: "#3b82f6" }}>
                                 💡 Follow-up Response
                               </div>
                               <div style={{ 
                                 fontSize: "1.0rem", 
                                 lineHeight: "1.5",
                                 whiteSpace: "pre-wrap",
                                 color: "#d1d5db",
                                 marginBottom: "12px"
                               }}>
                                 {processCodeContent(msg.explanation)}
                               </div>
                               
                               {msg.recommendations && (
                                 <div style={{ 
                                   background: "#2a2a3a", 
                                   padding: "12px", 
                                   borderRadius: "6px",
                                   marginTop: "12px",
                                   border: "1px solid #4a4a5a"
                                 }}>
                                   <div style={{ fontWeight: "bold", marginBottom: "8px", color: "#f59e0b" }}>
                                     💡 Recommendations:
                                   </div>
                                   <div style={{ 
                                     fontSize: "0.95rem",
                                     lineHeight: "1.5",
                                     whiteSpace: "pre-wrap",
                                     color: "#d1d5db"
                                   }}>
                                     {processCodeContent(msg.recommendations)}
                                   </div>
                                 </div>
                               )}
                             </div>
                           )}

                           {/* Regular API generation response */}
                           {msg.apiSpec && (
                             <>
                               <div style={{ fontWeight: "bold", marginBottom: 8, fontSize: "1.1rem" }}>API Spec:</div>
                               <CodeBlock code={processCodeContent(msg.apiSpec)} language="yaml" />
                             </>
                           )}
                                                     {/* File Hierarchy - only show if available */}
                           {msg.fileTree && (
                             <>
                               <div style={{ fontWeight: "bold", margin: "18px 0 8px 0", fontSize: "1.1rem" }}>File Hierarchy:</div>
                               <FileTreeView files={msg.fileTree} />
                             </>
                           )}
                           
                           {/* Code Files - only show if available */}
                           {msg.codeFiles && msg.codeFiles.length > 0 && (
                             <>
                               <div style={{ fontWeight: "bold", margin: "18px 0 8px 0", fontSize: "1.1rem" }}>Code Files ({msg.codeFiles.length} files):</div>
                               {msg.codeFiles.map((file, i) => {
                             const getFileLanguage = (fileName) => {
                               const ext = fileName.split('.').pop()?.toLowerCase();
                               const langMap = {
                                 'java': 'java',
                                 'py': 'python',
                                 'js': 'javascript',
                                 'ts': 'typescript',
                                 'yaml': 'yaml',
                                 'yml': 'yaml',
                                 'json': 'json',
                                 'xml': 'xml',
                                 'sql': 'sql',
                                 'sh': 'bash',
                                 'dockerfile': 'docker',
                                 'properties': 'properties',
                                 'gradle': 'gradle'
                               };
                               return langMap[ext] || 'text';
                             };

                             return (
                               <div key={i} style={{ marginBottom: "20px" }}>
                                 <div style={{
                                   background: "#2a2a2a",
                                   padding: "8px 12px",
                                   borderRadius: "5px 5px 0 0",
                                   border: "1px solid #444",
                                   borderBottom: "none",
                                   fontWeight: "bold",
                                   color: "#10a37f"
                                 }}>
                                   📄 {file.name}
                                 </div>
                                 <div style={{ border: "1px solid #444", borderTop: "none", borderRadius: "0 0 5px 5px" }}>
                                   <CodeBlock 
                                     code={processCodeContent(file.content)} 
                                     language={getFileLanguage(file.name)}
                                   />
                                 </div>
                               </div>
                                                              );
                               })}
                             </>
                           )}
                            
                           {/* Architecture Flow - only show if available */}
                           {msg.archFlow && (
                             <>
                               <div style={{ fontWeight: "bold", margin: "18px 0 8px 0", fontSize: "1.1rem" }}>Architecture Flow:</div>
                               <CodeBlock code={processCodeContent(msg.archFlow)} language="text" />
                             </>
                           )}
                          
                          {/* Deployment Section */}
                          {msg.deploymentInstructions && (
                            <>
                              <div style={{ fontWeight: "bold", margin: "18px 0 8px 0", fontSize: "1.1rem" }}>Deployment Instructions:</div>
                              <div style={{
                                background: "#181818",
                                padding: "1em",
                                borderRadius: "10px",
                                marginTop: "10px",
                                marginBottom: "10px",
                                border: "1px solid #10a37f",
                                fontSize: "0.9em",
                                lineHeight: "1.5"
                              }}>
                                                                 <pre style={{ margin: 0, whiteSpace: "pre-wrap" }}>{processCodeContent(msg.deploymentInstructions)}</pre>
                              </div>
                            </>
                          )}

                          {/* Build Script */}
                          {msg.buildScript && (
                            <>
                                                             <div style={{ fontWeight: "bold", margin: "18px 0 8px 0", fontSize: "1.1rem" }}>Build Script:</div>
                               <CodeBlock code={processCodeContent(msg.buildScript)} language="bash" />
                            </>
                          )}

                                                     {/* Deployment Actions */}
                           <div style={{ marginTop: "20px", display: "flex", gap: "10px", flexWrap: "wrap" }}>
                             <button
                               onClick={() => handleDeploy('aws')}
                               style={{
                                 background: "#10a37f",
                                 color: "#fff",
                                 border: "none",
                                 borderRadius: "8px",
                                 padding: "10px 20px",
                                 cursor: "pointer",
                                 fontSize: "1rem"
                               }}
                             >
                               🚀 Deploy to AWS
                             </button>
                             <button
                               onClick={() => handleDeploy('docker')}
                               style={{
                                 background: "#3b82f6",
                                 color: "#fff",
                                 border: "none",
                                 borderRadius: "8px",
                                 padding: "10px 20px",
                                 cursor: "pointer",
                                 fontSize: "1rem"
                               }}
                             >
                               🐳 Deploy with Docker
                             </button>
                             <button
                               onClick={() => handleDownloadCode()}
                               style={{
                                 background: "#f59e0b",
                                 color: "#fff",
                                 border: "none",
                                 borderRadius: "8px",
                                 padding: "10px 20px",
                                 cursor: "pointer",
                                 fontSize: "1rem"
                               }}
                             >
                               📦 Download Code
                             </button>
                           </div>
                          
                          {msg.s3Url && (
                            <div style={{ marginTop: "10px" }}>
                              <a href={msg.s3Url} target="_blank" rel="noopener noreferrer" style={{ color: "#10a37f" }}>
                                Download Full Artifact (JSON)
                              </a>
                            </div>
                          )}
                        </>
                      )}
                    </>
                  )}
                </div>
              </div>
            ))
          )}
        </div>
        <form
          style={{
            display: "flex",
            alignItems: "center",
            padding: "24px 36px",
            background: "#23272f",
            borderRadius: "0 0 18px 18px",
            boxShadow: "0 -2px 8px rgba(0,0,0,0.08)",
            fontSize: "1.18rem"
          }}
          onSubmit={e => {
            e.preventDefault();
            if (!loading && (input || file)) handleSend();
          }}
        >
          {/* Stack Selector */}
          <select
            value={selectedStack}
            onChange={e => setSelectedStack(e.target.value)}
            disabled={loading}
            style={{
              background: "#181818",
              color: "#fff",
              border: "none",
              borderRadius: 8,
              padding: "12px",
              marginRight: 12,
              fontSize: "1rem",
              minWidth: "150px"
            }}
          >
            <option value="fastapi-python">🐍 FastAPI (Python)</option>
            <option value="express-nodejs">🟢 Express.js (Node.js)</option>
                              <option value="spring-boot-java">☕ Spring Boot (Java)</option>
            <option value="dotnet-csharp">🔷 .NET Core (C#)</option>
            <option value="django-python">🐍 Django (Python)</option>
            <option value="flask-python">🐍 Flask (Python)</option>
            <option value="nestjs-typescript">🟢 NestJS (TypeScript)</option>
            <option value="gin-golang">🔵 Gin (Go)</option>
            <option value="rails-ruby">💎 Rails (Ruby)</option>
            <option value="laravel-php">🐘 Laravel (PHP)</option>
          </select>
          
          <textarea
            placeholder={messages.some(msg => msg.type === "agent" && msg.codeFiles && msg.codeFiles.length > 0) 
              ? "Ask follow-up questions about the generated code or request modifications..." 
              : "Describe your API requirements (e.g., e-commerce, healthcare, finance, logistics, etc.)"}
            value={input}
            onChange={e => setInput(e.target.value)}
            disabled={loading}
            rows={1}
            style={{
              flex: 1,
              resize: "none",
              overflow: "hidden",
              minHeight: 48,
              maxHeight: 760,
              background: "#181818",
              color: "#fff",
              border: "none",
              borderRadius: 8,
              padding: "12px",
              marginRight: 12,
              fontSize: "1.1rem",
              lineHeight: 1.5,
              width: "100%",
              minWidth: 120,
              maxWidth: 1000
            }}
            onInput={e => {
              e.target.style.height = 'auto';
              e.target.style.height = (e.target.scrollHeight) + 'px';
              e.target.style.height = (e.target.scrollHeight) - 'px';
            }}
          />
          <label
            style={{
              display: "inline-block",
              background: "#181818",
              color: "#10a37f",
              borderRadius: 8,
              padding: "10px 16px",
              cursor: "pointer",
              marginRight: 12,
              fontSize: "1.1rem"
            }}
          >
            Upload
            <input
              type="file"
              hidden
              onChange={e => setFile(e.target.files[0])}
            />
          </label>
          <button
            type="submit"
            disabled={loading || (!input && !file)}
            style={{
              background: "#10a37f",
              color: "#fff",
              fontWeight: "bold",
              border: "none",
              borderRadius: 8,
              padding: "10px 24px",
              cursor: loading || (!input && !file) ? "not-allowed" : "pointer",
              opacity: loading || (!input && !file) ? 0.6 : 1,
              fontSize: "1.1rem"
            }}
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}