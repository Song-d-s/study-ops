class EventEmitter {
    constructor() {
        this.events = new Map();
    }
    subscribe(eventName, callback) {
        if (!this.events.has(eventName)) this.events.set(eventName, new Set());
        const group = this.events.get(eventName);
        group.add(callback);
        return {unsubscribe() { group.delete(callback); }};
    }
    emit(eventName, args = []) {
        const group = this.events.get(eventName);
        return group ? Array.from(group, fn => fn(...args)) : [];
    }
}
