import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '../../../index.css'
import {ConfigSet} from "../UpperComponents/ConfigSet.tsx"
createRoot(document.getElementById('root')!).render(
  <StrictMode>
  <div  className="w-[600px] h-[1100px]">
    <ConfigSet />
  </div>
  </StrictMode>,
)
