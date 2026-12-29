var flat = function(arr, n) {
    const result = [];
    const stack = [[arr, 0, n]];
    while (stack.length) {
        const frame = stack[stack.length - 1];
        if (frame[1] === frame[0].length) {
            stack.pop();
            continue;
        }
        const value = frame[0][frame[1]++];
        if (frame[2] > 0 && Array.isArray(value)) {
            stack.push([value, 0, frame[2] - 1]);
        } else result.push(value);
    }
    return result;
};
