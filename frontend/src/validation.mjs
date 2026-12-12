export function isValidTitle(value) {
    return value.trim().length > 0 && value.trim().length <= 80;
}

export function isValidCategory(value) {
    return value.trim().length > 0 && value.trim().length <= 30;
}
