// @ts-check
import {nonull} from './utils.js';
const worker = new Worker("./trainer-worker.js", {
	type: "module",
});

/** @type {HTMLInputElement} */
let inputx = nonull(document.querySelector("#inp_x"));
/** @type {HTMLInputElement} */
let inputy = nonull(document.querySelector("#inp_y"));
/** @type {HTMLInputElement} */
var out = nonull(document.querySelector("#inp_result"));
/** @type {HTMLButtonElement} */
let add_action = nonull(document.querySelector("#add_btn"));
/** @type {HTMLButtonElement} */
let step_action = nonull(document.querySelector("#train_step_btn"));
/** @type {HTMLButtonElement} */
let start_action = nonull(document.querySelector("#train_start_btn"));
/** @type {HTMLButtonElement} */
let stop_action = nonull(document.querySelector("#train_stop_btn"));
/** @type {HTMLSpanElement} */
let epoch_current = nonull(document.querySelector("#epoch-current"));
/** @type {HTMLSpanElement} */
let epoch_total = nonull(document.querySelector("#epoch-total"));
/** @type {HTMLSpanElement} */
let loss_current = nonull(document.querySelector("#loss-current"));


/** @type {HTMLInputElement} */
let epochs_box = nonull(document.querySelector("#epochs-box"));
/** @type {HTMLInputElement} */
let epochs_slider = nonull(document.querySelector("#epochs-slider"));

/** @type {HTMLInputElement} */
let inputlen_box = nonull(document.querySelector("#inputlen-box"));
/** @type {HTMLInputElement} */
let inputlen_slider = nonull(document.querySelector("#inputlen-slider"));

let step_disabled = false;

worker.postMessage({type : "init"});

function predictValue(){
	let ix = parseInt(inputx.value);
	let iy = parseInt(inputy.value);
	worker.postMessage({
		type: "predict",
		x: ix,
		y: iy,
	});
}

/**
	* @param {boolean} disable
*/
function disableControls(disable){
	epochs_box.disabled = disable
	epochs_slider.disabled = disable
	inputlen_box.disabled = disable
	inputlen_slider.disabled = disable;
}

function trainStep(){
	if (step_disabled) return;
	worker.postMessage({type:"step"});
}

function trainStart(){
	worker.postMessage({type: "start"});
	disableControls(true);
	step_action.disabled = true;
	step_disabled = true;
}

function trainStop(){
	worker.postMessage({type : "stop"});
	step_action.disabled = false;
	step_disabled = false;
}

add_action.addEventListener("click", predictValue);
start_action.addEventListener("click", trainStart);
step_action.addEventListener("click", trainStep);
stop_action.addEventListener("click", trainStop);

epochs_slider.addEventListener("input", () => {
	epochs_box.value = epochs_slider.value;
});
epochs_box.addEventListener("input", () => {
	epochs_slider.value = epochs_box.value;
});

inputlen_slider.addEventListener("input", () => {
	inputlen_box.value = inputlen_slider.value;
});
inputlen_box.addEventListener("input", () => {
	inputlen_slider.value = inputlen_box.value;
});


worker.onmessage = ({data}) => {
	if (data.type === "init_reply"){
		epoch_total.innerHTML = String(data.epochs);
		epoch_current.innerHTML = String(0);
	}

	if (data.type === "epoch"){
		epoch_current.innerHTML = String(1000 - data.epoch + 1);
		loss_current.innerHTML = String(data.loss.toFixed(4));
	}

	if (data.type === "predict_result"){
		out.value = String(data.result);
	}

	if (data.type === "done"){
		disableControls(false);
		step_disabled = false;
		console.log("Training Complete");
	}
}
