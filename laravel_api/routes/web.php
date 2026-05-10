<?php

use App\Neuron\Agents\SupportAgent;
use Illuminate\Support\Facades\Route;
use NeuronAI\Chat\Messages\UserMessage;

Route::get('/', function () {
    return view('welcome');
});

Route::get('/support', function () {
    $agent = SupportAgent::make()
        ->chat(new UserMessage('I need to access my account. My user id is usr_002.'))
        ->getMessage();

    return [
        'message' => $agent->getContent(),
    ];
});
