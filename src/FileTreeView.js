// src/FileTreeView.js
import React from "react";

function FileTreeView({ files, level = 0 }) {
  if (!files || !Array.isArray(files)) return null;
  
  // Convert flat array of strings to hierarchical structure
  const buildTree = (filePaths) => {
    const tree = {};
    
    filePaths.forEach(path => {
      const parts = path.split('/');
      let current = tree;
      
      parts.forEach((part, index) => {
        if (!current[part]) {
          current[part] = {
            name: part,
            isFile: index === parts.length - 1,
            children: {}
          };
        }
        current = current[part].children;
      });
    });
    
    return tree;
  };
  
  const renderTree = (node, currentLevel = 0) => {
    const items = Object.values(node);
    
    return (
      <div style={{ marginLeft: currentLevel * 20 }}>
        {items.map((item, idx) => (
          <div key={idx} style={{ marginBottom: 2 }}>
            <div style={{
              color: item.isFile ? "#10a37f" : "#fff",
              fontSize: "0.9em",
              fontFamily: "monospace",
              display: "flex",
              alignItems: "center"
            }}>
              <span style={{ marginRight: 8 }}>
                {item.isFile ? "📄" : "📁"}
              </span>
              {item.name}
            </div>
            {Object.keys(item.children).length > 0 && (
              renderTree(item.children, currentLevel + 1)
            )}
          </div>
        ))}
      </div>
    );
  };
  
  const fileTree = buildTree(files);
  
  return (
    <div style={{
      background: "#181818",
      padding: "1em",
      borderRadius: "10px",
      marginTop: "10px",
      marginBottom: "10px",
      border: "1px solid #10a37f",
      fontFamily: "monospace",
      fontSize: "0.9em"
    }}>
      {renderTree(fileTree)}
    </div>
  );
}

export default FileTreeView;
