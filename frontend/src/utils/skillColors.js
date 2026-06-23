const PALETTE = [
  { bg: '#eaf2ff', color: '#3b6fd6' },
  { bg: '#fdeef2', color: '#d6487f' },
  { bg: '#eafaf1', color: '#1f9d63' },
  { bg: '#fff6e3', color: '#c9881b' },
  { bg: '#f3eeff', color: '#7b56d9' },
  { bg: '#e8fafb', color: '#1697a6' },
  { bg: '#fdefe8', color: '#d66631' },
  { bg: '#edeffd', color: '#5266d6' },
]

const hashString = (str) => {
  let hash = 0
  for (let i = 0; i < str.length; i += 1) {
    hash = (hash << 5) - hash + str.charCodeAt(i)
    hash |= 0
  }
  return Math.abs(hash)
}

export const getSkillColor = (skill) => {
  if (!skill) return PALETTE[0]
  return PALETTE[hashString(skill) % PALETTE.length]
}
