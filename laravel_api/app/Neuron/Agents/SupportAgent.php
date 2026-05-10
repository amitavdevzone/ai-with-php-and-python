<?php

declare(strict_types=1);

namespace App\Neuron\Agents;

use App\Neuron\Tools\AccountStatusTool;
use NeuronAI\Agent\Agent;
use NeuronAI\Agent\SystemPrompt;
use NeuronAI\Providers\AIProviderInterface;
use NeuronAI\Providers\Anthropic;
use NeuronAI\Providers\OpenAILike;
use NeuronAI\Tools\ToolInterface;
use NeuronAI\Tools\Toolkits\ToolkitInterface;

class SupportAgent extends Agent
{
    protected function provider(): AIProviderInterface
    {
        return new OpenAILike(
            baseUri: config('services.openrouter.base_uri'),
            key: config('services.openrouter.key'),
            model: config('services.openrouter.model'),
        );
    }

    protected function instructions(): string
    {
        return (string) new SystemPrompt(
            background: ["You are a support agent for a software company."],
            steps: ["If you are asked for something related to account status, not able to access account, or anything related to accounts, you should use the AccountStatusTool to get the information and see if you are able to help the user."],
        );
    }

    /**
     * @return ToolInterface[]|ToolkitInterface[]
     */
    protected function tools(): array
    {
        return [
            new AccountStatusTool,
        ];
    }

    /**
     * Attach middleware to nodes.
     */
    protected function middleware(): array
    {
        return [
            // ToolNode::class => [],
        ];
    }
}
