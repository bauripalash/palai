// @ts-check
import { nonull } from './utils.js';
const worker = new Worker('./trainer-worker.js', {
    type: 'module',
});

/** @type {HTMLInputElement} */
const inputx = nonull(document.querySelector('#inp_x'));
/** @type {HTMLInputElement} */
const inputy = nonull(document.querySelector('#inp_y'));
/** @type {HTMLInputElement} */
const out = nonull(document.querySelector('#inp_result'));
/** @type {HTMLButtonElement} */
const add_action = nonull(document.querySelector('#add_btn'));
/** @type {HTMLButtonElement} */
const step_action = nonull(document.querySelector('#train_step_btn'));
/** @type {HTMLButtonElement} */
const start_action = nonull(document.querySelector('#train_start_btn'));
/** @type {HTMLButtonElement} */
const stop_action = nonull(document.querySelector('#train_stop_btn'));
/** @type {HTMLButtonElement} */
const reset_action = nonull(document.querySelector('#train_reset_btn'));
/** @type {HTMLSpanElement} */
const epoch_current = nonull(document.querySelector('#epoch-current'));
/** @type {HTMLSpanElement} */
const epoch_total = nonull(document.querySelector('#epoch-total'));
/** @type {HTMLSpanElement} */
const loss_current = nonull(document.querySelector('#loss-current'));
/** @type {HTMLInputElement} */
const epochs_box = nonull(document.querySelector('#epochs-box'));
/** @type {HTMLInputElement} */
const epochs_slider = nonull(document.querySelector('#epochs-slider'));

/** @type {HTMLInputElement} */
const inputlen_box = nonull(document.querySelector('#inputlen-box'));
/** @type {HTMLInputElement} */
const inputlen_slider = nonull(document.querySelector('#inputlen-slider'));

/** @type {HTMLSpanElement} */
const eqspan_w1 = nonull(document.querySelector('#eq-w1'));
/** @type {HTMLSpanElement} */
const eqspan_w2 = nonull(document.querySelector('#eq-w2'));
/** @type {HTMLSpanElement} */
const eqspan_b = nonull(document.querySelector('#eq-b'));

let step_disabled = false;

let state = {
    epochs: 1000,
    curepoch: 0,
    inputlen: 1000,
    learn_rate: 0.0001,
    loss: 0.0,
    weights: {
        w1: 0.0,
        w2: 0.0,
        b: 0.0,
    },
};

worker.postMessage({ type: 'init' });

function predictValue() {
    let ix = parseInt(inputx.value);
    let iy = parseInt(inputy.value);
    worker.postMessage({
        type: 'predict',
        x: ix,
        y: iy,
    });
}

// Sync html stat viwers to current data
function updateEqDisplay() {
    eqspan_w1.innerHTML = String(state.weights.w1.toFixed(4));
    eqspan_w2.innerHTML = String(state.weights.w2.toFixed(4));
    eqspan_b.innerHTML = String(state.weights.b.toFixed(4));
    epoch_current.innerHTML = String(state.curepoch);
    loss_current.innerHTML = String(state.loss.toFixed(4));
}

/**
 * Disable Epoch, InputLen Controllers
 * @param {boolean} disable
 */
function disableControls(disable) {
    epochs_box.disabled = disable;
    epochs_slider.disabled = disable;
    inputlen_box.disabled = disable;
    inputlen_slider.disabled = disable;
}

function trainStep() {
    if (step_disabled) return;
    worker.postMessage({ type: 'step' });
}

function trainStart() {
    worker.postMessage({ type: 'start' });
    disableControls(true);
    step_action.disabled = true;
    step_disabled = true;
}

function trainStop() {
    worker.postMessage({ type: 'stop' });
    disableControls(false);
    step_action.disabled = false;
    step_disabled = false;
}

function trainReset() {
    const epochs = parseInt(epochs_slider.value);
    const inputlen = parseInt(inputlen_slider.value);

    worker.postMessage({
        type: 'reset',
    });

    disableControls(false);

    worker.postMessage({
        type: 'init',
        epochs: epochs,
        inputlen: inputlen,
    });
}

add_action.addEventListener('click', predictValue);
start_action.addEventListener('click', trainStart);
step_action.addEventListener('click', trainStep);
stop_action.addEventListener('click', trainStop);
reset_action.addEventListener('click', trainReset);

epochs_slider.addEventListener('input', () => {
    epochs_box.value = epochs_slider.value;
});
epochs_box.addEventListener('input', () => {
    epochs_slider.value = epochs_box.value;
});

inputlen_slider.addEventListener('input', () => {
    inputlen_box.value = inputlen_slider.value;
});
inputlen_box.addEventListener('input', () => {
    inputlen_slider.value = inputlen_box.value;
});

worker.onmessage = ({ data }) => {
    if (data.type === 'init_reply') {
        state.inputlen = data.inputlen;
        state.epochs = data.epochs;
        state.weights = data.weights;
        state.curepoch = 0;
        state.loss = 0.0;
        epoch_total.innerHTML = String(state.epochs);
        updateEqDisplay();
    }

    if (data.type === 'epoch') {
        state.loss = data.loss;
        state.weights = data.weights;
        state.curepoch = state.epochs - data.epoch + 1;
        updateEqDisplay();
    }

    if (data.type === 'predict_result') {
        out.value = String(data.result);
    }

    if (data.type === 'done') {
        disableControls(false);
        step_disabled = false;
        console.log('Training Complete');
    }
};
