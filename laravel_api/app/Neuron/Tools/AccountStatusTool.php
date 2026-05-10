<?php

declare(strict_types=1);

namespace App\Neuron\Tools;

use NeuronAI\Tools\PropertyType;
use NeuronAI\Tools\Tool;
use NeuronAI\Tools\ToolProperty;

class AccountStatusTool extends Tool
{
    public function __construct()
    {
        // Define Tool name and description
        parent::__construct(
            'AccountStatusTool',
            'This tool will return the details of a user account It will give the following details: name, plan, status, and expires_at. This will needs a user id to be passed in as an input.',
        );
    }

    /**
     * Properties are the input arguments of the __invoke method.
     */
    protected function properties(): array
    {
        return [
            new ToolProperty(
                name: 'user_id',
                type: PropertyType::STRING,
                description: 'the id of the user to get the account status for',
                required: true,
            ),
        ];
    }

    /**
     * Implementing the tool logic
     */
    public function __invoke(string $user_id): string
    {
        // Read the accounts.json file
        $accounts = json_decode(file_get_contents(storage_path('app/accounts.json')), true);

        $user = array_filter($accounts['users'], function ($user) use ($user_id) {
            return $user['id'] === $user_id;
        });

        if (empty($user)) {
            return 'User not found';
        }

        return json_encode($user);
    }
}
