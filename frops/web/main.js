// @ts-check

import { FropsAoModel } from "./model.js";


/** @type {HTMLInputElement | null} */
var inputx = document.querySelector("#inp_x");
/** @type {HTMLInputElement | null} */
var inputy = document.querySelector("#inp_y");
/** @type {HTMLInputElement | null} */
var out = document.querySelector("#inp_result")
/** @type {HTMLButtonElement | null} */
var add_action = document.querySelector("#add_btn");

function useModel(){
	var mode = new FropsAoModel(Math.random(), Math.random(), Math.random());
	var x = parseInt(inputx?.value);
	var y = parseInt(inputy?.value)
	out.value = String(mode.predict(x, y));
}

add_action?.addEventListener("click", useModel);
