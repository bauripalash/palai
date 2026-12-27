// @ts-check

/**
 * Force cast type to NonNull
 * @template T
 * @param {T} val
 * @returns {NonNullable<T>}
 */
export function nonull(val) {
    if (val === null || val === undefined) {
        throw new Error(`Unexpected null or undefined value`);
    }

    return /** @type {NonNullable<T>} */ (val);
}

/**
 * @param {number} min
 * @param {number} max
 * @returns {number}
 */
export function randInt(min, max) {
    min = Math.ceil(min);
    max = Math.floor(max);
    return Math.floor(Math.random() * (max - min + 1)) + min;
}

/**
 * @param {number} mx
 */
export function genAdditionSet(mx) {
    const x = randInt(0, mx);
    const y = randInt(0, mx);

    const z = x + y;
    return [x, y, z];
}
