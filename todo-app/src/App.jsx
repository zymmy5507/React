import React, { useState } from 'react'


const App = () => {
  const [input,setInput] = useState("");
  const [task, setTask] = useState([]);

  const addTask = () => {
    if(input.trim() === "") return;

    setTask([...task, input]);
    setInput("");
  }
  return (
    <div>
      <h1>My Todo App</h1>

      <input
      type="text"
      placeholder="Enter your task..."
      value={input}
      onChange={(e) => setInput(e.target.value)}
      />


      <button onClick={addTask}>Add Task</button>

      <ul>
        {task.map((t, index) => (
          <li key={index}>{t}</li>
        ))}
      </ul>

    </div>
  )
}

export default App