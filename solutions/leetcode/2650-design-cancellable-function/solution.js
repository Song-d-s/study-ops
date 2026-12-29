var cancellable = function(generator) {
    let cancel, cancelled = false;
    const signal = new Promise((_, reject) => {
        cancel = () => {
            if (!cancelled) {
                cancelled = true;
                reject("Cancelled");
            }
        };
    });
    signal.catch(() => {});
    const promise = (async () => {
        let step = generator.next();
        while (!step.done) {
            let value;
            try {
                value = await (cancelled ? step.value : Promise.race([step.value, signal]));
            } catch (err) {
                step = generator.throw(err);
                continue;
            }
            step = generator.next(value);
        }
        return step.value;
    })();
    return [cancel, promise];
};
