export function setStatus(elements, message, isError =false,){
    elements.status.textContent = message;
    elements.status.classList.toggle("is-error", isError)
}